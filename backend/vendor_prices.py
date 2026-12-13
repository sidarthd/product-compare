"""Find the top 5 online vendors for a product — both price-wise and ratings-wise —
using a quick Google search (via Gemini Google Search grounding, Serper, or SerpApi).

Supported search providers (tried in order based on configured env vars):
  1. Gemini API with Google Search         (GEMINI_API_KEY)
  2. Serper.dev Google Shopping / Search   (SERPER_API_KEY)
  3. SerpApi Google Shopping               (SERPAPI_API_KEY)
  4. Built-in DEMO fallback                (when no search API key is set)

Returns both:
  - `top_by_price`:  top 5 online vendors sorted by lowest price (INR)
  - `top_by_rating`: top 5 online vendors sorted by Bayesian-weighted rating
  - `offers`:        alias for `top_by_price` (backwards compatibility)

Results are cached in memory for 6 hours.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import logging
import os
import random
import re
import time
from urllib.parse import quote_plus, urlparse

import httpx
from pydantic import BaseModel, Field

log = logging.getLogger(__name__)

GEMINI_MODEL = os.getenv("GEMINI_SEARCH_MODEL", os.getenv("GEMINI_MODEL", "gemini-3.8-flash"))
GEMINI_FALLBACK_MODELS = [
    GEMINI_MODEL,
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite",
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
]
GEMINI_API_BASE = os.getenv("GEMINI_API_BASE", "https://generativelanguage.googleapis.com").rstrip("/")
CACHE_SECONDS = 6 * 3600
_cache: dict[str, tuple[float, dict]] = {}
_img_cache: dict[str, tuple[float, list[str]]] = {}
_working_gemini_model: str | None = None


class Offer(BaseModel):
    seller: str = Field(description="Shop or website name, e.g. 'Croma'")
    product: str = Field(description="Exact product name as listed")
    price_inr: float = Field(description="Price in rupees, as shown on the page")
    url: str = Field(description="Page URL where this price was seen, copied exactly")
    image: str | None = Field(default=None, description="Product image URL from vendor or Google Images")
    rating: float | None = Field(default=None, description="Seller or product rating out of 5, if shown")
    rating_count: int | None = Field(default=None, description="Number of ratings/reviews, if shown")
    score: float = Field(default=0.0, description="Bayesian rating score used for ranking")
    note: str | None = Field(default=None, description="e.g. 'out of stock', 'price from search snippet'")
    demo: bool = False


def configured_provider() -> str | None:
    if os.getenv("SERPER_API_KEY"):
        return "serper"
    if os.getenv("SERPAPI_API_KEY"):
        return "serpapi"
    if os.getenv("GEMINI_API_KEY"):
        return "gemini_google_search"
    return None


def _domain(url: str) -> str:
    host = urlparse(url).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def _rating_score(rating: float | None, count: int | None, prior: float = 3.8, weight: int = 25) -> float:
    """Bayesian average so a 5.0 from 2 reviews ranks below a 4.6 from 2,000 reviews."""
    if rating is None or rating <= 0:
        return 0.0
    c = max(0, int(count or 0))
    return round((prior * weight + rating * c) / (weight + c), 3)


def _parse_inr(val) -> float | None:
    if isinstance(val, (int, float)):
        return float(val) if val > 0 else None
    if not isinstance(val, str):
        return None
    cleaned = re.sub(r"[^\d.]", "", val.replace(",", ""))
    try:
        num = float(cleaned)
        return num if num > 0 else None
    except ValueError:
        return None


def _finalize(raw_offers: list[Offer], provider: str, searched: int, dropped: int,
              n: int, note: str | None = None, status: str = "ok") -> dict:
    deduped: list[Offer] = []
    seen: set[tuple[str, int]] = set()
    for o in raw_offers:
        if not o.url.startswith("https://") or o.price_inr <= 0:
            continue
        k = (_domain(o.url), round(o.price_inr))
        if k in seen:
            continue
        seen.add(k)
        if o.rating is not None and (o.rating < 0 or o.rating > 5):
            o.rating = None
        o.score = _rating_score(o.rating, o.rating_count)
        deduped.append(o)

    by_price = sorted(deduped, key=lambda o: o.price_inr)[:n]
    by_rating = sorted(
        deduped,
        key=lambda o: (o.score, o.rating or 0.0, o.rating_count or 0, -o.price_inr),
        reverse=True,
    )[:n]

    return {
        "status": status,
        "provider": provider,
        "searched": searched,
        "dropped": dropped,
        "note": note,
        "offers": [o.model_dump() for o in by_price],
        "top_by_price": [o.model_dump() for o in by_price],
        "top_by_rating": [o.model_dump() for o in by_rating],
    }


def _gemini_err_msg(r: httpx.Response) -> str:
    try:
        return r.json().get("error", {}).get("message") or f"HTTP {r.status_code}"
    except ValueError:
        return f"HTTP {r.status_code}"


async def _search_gemini(subcategory: str, category: str, city: str | None, n: int) -> dict:
    global _working_gemini_model
    api_key = os.getenv("GEMINI_API_KEY", "")
    loc_hint = f" (prefer sellers delivering to {city})" if city else ""
    prompt = (
        f"Do a Google search for current online prices and seller/product ratings in India for: "
        f"{subcategory} (category: {category}){loc_hint}.\n"
        f"Return ONLY a JSON object with an 'offers' array of up to 10 listings from Indian online sellers "
        f"(e.g. Amazon.in, Flipkart, Croma, Reliance Digital, Vijay Sales, Tata CLiQ, brand stores). "
        f"Each item must have: seller (string), product (string), price_inr (number), "
        f"rating (number 1-5 or null), rating_count (integer or null), url (exact https URL from search results), "
        f"note (string or null)."
    )
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "tools": [{"google_search": {}}],
        "generationConfig": {"temperature": 0.1},
    }

    candidates = ([_working_gemini_model] if _working_gemini_model else []) + [
        m for m in GEMINI_FALLBACK_MODELS if m != _working_gemini_model
    ]
    # Preserve order while deduplicating
    models_to_try = list(dict.fromkeys(candidates))

    r: httpx.Response | None = None
    last_err = ""
    async with httpx.AsyncClient(timeout=30) as client:
        for model in models_to_try:
            url = f"{GEMINI_API_BASE}/v1beta/models/{model}:generateContent?key={api_key}"
            r = await client.post(url, json=body)
            if r.status_code == 200:
                _working_gemini_model = model
                break
            last_err = _gemini_err_msg(r)
            if r.status_code in (404, 429):
                log.warning("Gemini model %s returned %s (%s); trying next fallback", model, r.status_code, last_err)
                continue
            break

    if r is None or r.status_code != 200:
        code = r.status_code if r is not None else 0
        if code == 429:
            raise RuntimeError(f"QUOTA_429:{last_err}")
        if code in (400, 403) and ("grounding" in last_err.lower() or "search" in last_err.lower() or "billing" in last_err.lower()):
            raise RuntimeError(
                f"Gemini Google Search grounding is not enabled on this Free Tier key ({last_err}). "
                "Enable Pay-as-you-go in Google AI Studio (includes 5,000 free searches/month) or set SERPER_API_KEY."
            )
        raise RuntimeError(f"Gemini HTTP {code}: {last_err}")

    data = r.json()
    cand = (data.get("candidates") or [{}])[0]
    text = "".join(p.get("text", "") for p in (cand.get("content") or {}).get("parts", []))
    chunks = (cand.get("groundingMetadata") or {}).get("groundingChunks") or []
    found_urls = {c.get("web", {}).get("uri", "") for c in chunks if c.get("web", {}).get("uri")}
    found_domains = {_domain(u) for u in found_urls if u}

    m = re.search(r"\{[\s\S]*\}", text)
    if not m:
        raise RuntimeError("Gemini search did not return structured JSON")
    parsed = json.loads(m.group(0))
    raw = parsed.get("offers", []) if isinstance(parsed, dict) else []
    offers: list[Offer] = []
    dropped = 0
    for it in raw:
        try:
            o = Offer(**it)
        except Exception:
            dropped += 1
            continue
        if found_urls and o.url not in found_urls and _domain(o.url) not in found_domains:
            dropped += 1
            continue
        offers.append(o)
    return _finalize(offers, "gemini_google_search", len(found_urls), dropped, n)


async def _search_serper(subcategory: str, category: str, city: str | None, n: int) -> dict:
    api_key = os.getenv("SERPER_API_KEY", "")
    q = f"{subcategory} price India"
    payload = {"q": q, "gl": "in", "hl": "en", "num": 20}
    if city:
        payload["location"] = f"{city}, India"
    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.post(
            "https://google.serper.dev/shopping",
            json=payload,
            headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
        )
    if r.status_code != 200:
        raise RuntimeError(f"Serper HTTP {r.status_code}")
    items = r.json().get("shopping", [])
    offers: list[Offer] = []
    for it in items:
        price = _parse_inr(it.get("price"))
        link = it.get("link") or ""
        if not price or not link.startswith("https://"):
            continue
        rating = it.get("rating")
        count = it.get("ratingCount")
        img = it.get("imageUrl") or it.get("thumbnailUrl")
        offers.append(Offer(
            seller=it.get("source") or _domain(link) or "Online Seller",
            product=it.get("title") or subcategory,
            price_inr=price,
            url=link,
            image=img if isinstance(img, str) and img.startswith("https://") else None,
            rating=float(rating) if rating is not None else None,
            rating_count=int(count) if count is not None else None,
            note=it.get("delivery") or None,
        ))
    return _finalize(offers, "serper", len(items), 0, n)


async def _search_serpapi(subcategory: str, category: str, city: str | None, n: int) -> dict:
    api_key = os.getenv("SERPAPI_API_KEY", "")
    params = {
        "engine": "google_shopping",
        "q": f"{subcategory} price India",
        "gl": "in",
        "hl": "en",
        "api_key": api_key,
    }
    if city:
        params["location"] = f"{city}, India"
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.get("https://serpapi.com/search.json", params=params)
    if r.status_code != 200:
        raise RuntimeError(f"SerpApi HTTP {r.status_code}")
    items = r.json().get("shopping_results", [])
    offers: list[Offer] = []
    for it in items:
        price = _parse_inr(it.get("extracted_price") or it.get("price"))
        link = it.get("link") or it.get("product_link") or ""
        if not price or not link.startswith("https://"):
            continue
        rating = it.get("rating")
        count = it.get("reviews")
        img = it.get("thumbnail") or it.get("image")
        offers.append(Offer(
            seller=it.get("source") or _domain(link) or "Online Seller",
            product=it.get("title") or subcategory,
            price_inr=price,
            url=link,
            image=img if isinstance(img, str) and img.startswith("https://") else None,
            rating=float(rating) if rating is not None else None,
            rating_count=int(count) if count is not None else None,
            note=it.get("delivery") or None,
        ))
    return _finalize(offers, "serpapi", len(items), 0, n)


def demo_offers(subcategory: str, category: str, city: str | None, n: int = 5) -> dict:
    """Fictional DEMO online vendors (with both prices and ratings) when no search API key is set."""
    seed = int(hashlib.sha256(f"{category}|{subcategory}".encode()).hexdigest()[:12], 16)
    rng = random.Random(seed)
    q = quote_plus(f"{subcategory} India")
    sellers = [
        ("Amazon.in", f"https://www.amazon.in/s?k={q}"),
        ("Flipkart", f"https://www.flipkart.com/search?q={q}"),
        ("Croma", f"https://www.croma.com/searchB?q={q}"),
        ("Reliance Digital", f"https://www.reliancedigital.in/search?q={q}"),
        ("Vijay Sales", f"https://www.vijaysales.com/search/{q}"),
        ("Tata CLiQ", f"https://www.tatacliq.com/search/?searchCategory=all&text={q}"),
        ("JioMart", f"https://www.jiomart.com/search/{q}"),
    ]
    base_price = rng.choice([2499, 4999, 9999, 15999, 24999, 39999, 54999])
    offers: list[Offer] = []
    for seller, url in sellers:
        price = round(base_price * rng.uniform(0.88, 1.15) / 10) * 10 - 1
        rating = round(rng.uniform(3.7, 4.8), 1)
        count = rng.randint(45, 4200)
        offers.append(Offer(
            seller=f"{seller} (DEMO)",
            product=f"{subcategory} — Sample Listing",
            price_inr=float(price),
            url=url,
            rating=rating,
            rating_count=count,
            note="Fictional DEMO price & rating",
            demo=True,
        ))
    note = (
        "No live Google search key configured (set GEMINI_API_KEY, SERPER_API_KEY, or "
        "SERPAPI_API_KEY for live Google search). Showing fictional DEMO online vendors."
    )
    return _finalize(offers, "demo", 0, 0, n, note=note, status="demo")


async def google_image_urls(query: str, limit: int = 15) -> list[str]:
    """Return a list of unique product image URLs from Google Images (cached 6h)."""
    q = " ".join((query or "").split())
    if not q:
        return []
    key = q.lower()
    hit = _img_cache.get(key)
    if hit and hit[0] > time.time():
        return list(hit[1])

    urls: list[str] = []
    seen: set[str] = set()
    serper_key = os.getenv("SERPER_API_KEY", "")
    serpapi_key = os.getenv("SERPAPI_API_KEY", "")
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            if serper_key:
                r = await client.post(
                    "https://google.serper.dev/images",
                    json={"q": q, "gl": "in", "hl": "en", "num": max(10, limit)},
                    headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
                )
                if r.status_code == 200:
                    for it in r.json().get("images", []):
                        cand = it.get("thumbnailUrl") or it.get("imageUrl")
                        if isinstance(cand, str) and cand.startswith("https://") and cand not in seen:
                            seen.add(cand)
                            urls.append(cand)
            elif serpapi_key:
                r = await client.get(
                    "https://serpapi.com/search.json",
                    params={"engine": "google_images", "q": q, "gl": "in", "hl": "en", "api_key": serpapi_key},
                )
                if r.status_code == 200:
                    for it in r.json().get("images_results", []):
                        cand = it.get("thumbnail") or it.get("original")
                        if isinstance(cand, str) and cand.startswith("https://") and cand not in seen:
                            seen.add(cand)
                            urls.append(cand)
    except Exception as e:
        log.debug("Google Images lookup failed for %r: %s", q, e)

    _img_cache[key] = (time.time() + CACHE_SECONDS, urls)
    return list(urls)


async def _fill_missing_images(result: dict, fallback_query: str) -> None:
    """Use vendor images first; fill any missing or duplicate offer images with unique Google Images URLs."""
    offers = list(result.get("top_by_price") or []) + list(result.get("top_by_rating") or [])
    used: set[str] = set()
    need_img: list[dict] = []
    for o in offers:
        img = o.get("image")
        if isinstance(img, str) and img.startswith("https://") and img not in used:
            used.add(img)
        else:
            o["image"] = None
            need_img.append(o)
    if not need_img:
        return
    queries = list({(o.get("product") or fallback_query) for o in need_img} | {fallback_query})
    results = await asyncio.gather(*(google_image_urls(q, limit=15) for q in queries))
    by_q = dict(zip(queries, results))
    fallback_pool = by_q.get(fallback_query, [])
    for o in need_img:
        q = o.get("product") or fallback_query
        pool = by_q.get(q, []) + fallback_pool
        picked = next((u for u in pool if u not in used), None)
        if picked:
            used.add(picked)
            o["image"] = picked


async def find_prices(subcategory: str, category: str, city: str | None, n: int = 5) -> dict:
    key = f"{category}|{subcategory}|{city or ''}|{n}".lower()
    hit = _cache.get(key)
    if hit and hit[0] > time.time():
        return hit[1]

    provider = configured_provider()
    if provider is None:
        return demo_offers(subcategory, category, city, n)

    try:
        if provider == "gemini_google_search":
            result = await _search_gemini(subcategory, category, city, n)
        elif provider == "serper":
            result = await _search_serper(subcategory, category, city, n)
        else:
            result = await _search_serpapi(subcategory, category, city, n)
        await _fill_missing_images(result, subcategory)
        _cache[key] = (time.time() + CACHE_SECONDS, result)
        return result
    except httpx.RequestError:
        return _unavailable("Could not reach the Google search API; online vendor search unavailable.")
    except Exception as e:
        msg = str(e)
        if msg.startswith("QUOTA_429:"):
            demo = demo_offers(subcategory, category, city, n)
            demo["note"] = (
                "Gemini Free Tier quota exceeded for Google Search grounding (requires Pay-as-you-go "
                "in Google AI Studio, which includes 5,000 free searches/month, or set SERPER_API_KEY "
                "for 2,500 free Google Shopping searches). Showing DEMO online vendors."
            )
            return demo
        log.error("Online vendor search (%s) failed: %s", provider, e)
        return _unavailable(f"Online vendor search failed ({e}).")


def _unavailable(note: str) -> dict:
    return {
        "status": "unavailable",
        "provider": configured_provider() or "none",
        "note": note,
        "offers": [],
        "top_by_price": [],
        "top_by_rating": [],
    }
