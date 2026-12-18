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
from collections import Counter
import hashlib
import json
import logging
import os
import random
import re
import time
from urllib.parse import parse_qs, quote_plus, urlparse

import httpx
from pydantic import BaseModel, Field

from .review_analyzer import analyze_reviews, bayesian_score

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
_site_review_cache: dict[str, tuple[float, list[dict]]] = {}
_direct_url_cache: dict[str, tuple[float, tuple[str, float | None, int | None, str | None, float | None]]] = {}
_page_review_cache: dict[str, tuple[float, tuple[float | None, float | None, int | None, list[dict]]]] = {}
_store_price_cache: dict[str, tuple[float, float | None]] = {}
_working_gemini_model: str | None = None


class Offer(BaseModel):
    seller: str = Field(description="Shop or website name, e.g. 'Croma'")
    product: str = Field(description="Exact product name as listed")
    price_inr: float = Field(description="Price in rupees, as shown on the page")
    url: str = Field(description="Page URL where this price was seen, copied exactly")
    image: str | None = Field(default=None, description="Product image URL from vendor or Google Images")
    rating: float | None = Field(default=None, description="Seller or product rating out of 5, if shown")
    rating_count: int | None = Field(default=None, description="Number of ratings/reviews, if shown")
    score: float = Field(default=0.0, description="Combined rating + review sentiment score used for ranking")
    review_sentiment: float | None = Field(default=None, description="Review text sentiment score (1-5)")
    review_summary: str | None = Field(default=None, description="Concise summary of website reviews")
    review_pros: list[str] = Field(default_factory=list, description="Positive themes from website reviews")
    review_cons: list[str] = Field(default_factory=list, description="Watch-outs from website reviews")
    reviews: list[dict] = Field(default_factory=list, description="Top review snippets from the website")
    reviews_analyzed: int = Field(default=0, description="Number of website review snippets compared")
    review_highlights: list[str] = Field(default_factory=list, exclude=True)
    note: str | None = Field(default=None, description="e.g. 'out of stock', 'price from search snippet'")
    price_verified: bool = Field(default=False, description="True when price_inr was verified directly on the destination webpage")
    price_source: str | None = Field(default=None, description="live_page, search_snippet, google_shopping, or demo")
    rating_verified: bool = Field(default=False, description="True when rating/rating_count was verified directly on the destination webpage")
    rating_source: str | None = Field(default=None, description="live_page, search_snippet, google_shopping, or demo")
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
    return bayesian_score(rating, count, prior=prior, weight=weight)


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


def _short_product_terms(text: str, max_words: int = 5) -> str:
    words = [w for w in re.split(r"\s+", text or "") if len(w) > 1 and w.isalnum()]
    return " ".join(words[:max_words])


_EXCLUDED_REVIEW_DOMAINS = ("amazon.in", "amazon.com", "trustpilot.com", "mouthshut.com")
_EXCLUDED_LINK_DOMAINS = ("trustpilot.com", "mouthshut.com")
_SELLER_DOMAINS = {
    "amazon.in": "amazon.in", "amazon": "amazon.in", "flipkart": "flipkart.com",
    "croma": "croma.com", "reliance digital": "reliancedigital.in", "vijay sales": "vijaysales.com",
    "tata cliq": "tatacliq.com", "jiomart": "jiomart.com", "bigbasket": "bigbasket.com",
    "blinkit": "blinkit.com", "zepto": "zeptonow.com", "nykaa": "nykaa.com",
    "myntra": "myntra.com", "ajio": "ajio.com", "meesho": "meesho.com", "snapdeal": "snapdeal.com",
    "purplle": "purplle.com", "tira": "tirabeauty.com", "sephora": "sephora.in",
    "the body shop": "thebodyshop.in", "bath & body works": "bathandbodyworks.in",
    "plum": "plumgoodness.com", "plum goodness": "plumgoodness.com",
    "mcaffeine": "mcaffeine.com", "mamaearth": "mamaearth.in", "minimalist": "beminimalist.co",
    "dot & key": "dotandkey.com", "forest essentials": "forestessentialsindia.com",
    "kama ayurveda": "kamaayurveda.in", "nivea": "nivea.in", "biotique": "biotique.com",
    "1mg": "1mg.com", "tata 1mg": "1mg.com", "pharmeasy": "pharmeasy.in",
    "netmeds": "netmeds.com", "apollo pharmacy": "apollopharmacy.in",
    "healthkart": "healthkart.com", "firstcry": "firstcry.com", "lenskart": "lenskart.com",
    "decathlon": "decathlon.in", "ikea": "ikea.com", "pepperfry": "pepperfry.com",
    "shoppers stop": "shoppersstop.com", "dmart": "dmart.in",
}


def _is_google_url(url: str) -> bool:
    dom = _domain(url)
    return dom == "google.com" or dom.startswith("google.") or dom.endswith(".google.com") or ".google." in dom


def _is_excluded_domain(dom: str) -> bool:
    return any(dom == ex or dom.endswith("." + ex) for ex in _EXCLUDED_REVIEW_DOMAINS)


def _is_excluded_link(dom: str) -> bool:
    return any(dom == ex or dom.endswith("." + ex) for ex in _EXCLUDED_LINK_DOMAINS)


def _unwrap_google_redirect(url: str) -> str:
    if not url or not _is_google_url(url):
        return url
    try:
        qs = parse_qs(urlparse(url).query)
        for param in ("q", "url", "adurl"):
            vals = qs.get(param)
            if vals and vals[0].startswith("https://") and not _is_google_url(vals[0]):
                return vals[0]
    except Exception:
        pass
    return url


async def _resolve_direct_url(offer: Offer, fallback_query: str) -> tuple[str, float | None, int | None, str | None, float | None]:
    """Replace a Google Search/Shopping URL with the seller's direct product page URL, price, and snippet rating/review."""
    unwrapped = _unwrap_google_redirect(offer.url)
    if not _is_google_url(unwrapped):
        return unwrapped, None, None, None, None
    short_prod = _short_product_terms(offer.product, 7) or _short_product_terms(fallback_query, 6)
    cache_key = f"{offer.seller}|{short_prod}".lower()
    hit = _direct_url_cache.get(cache_key)
    if hit and hit[0] > time.time():
        return hit[1]
    serper_key = os.getenv("SERPER_API_KEY", "")
    seller_clean = re.sub(r"\s*\(DEMO\)", "", offer.seller or "", flags=re.I).strip()
    seller_low = seller_clean.lower()
    known_dom = _SELLER_DOMAINS.get(seller_low) or (seller_low if "." in seller_low and " " not in seller_low else None)
    seller_tokens = [t.lower() for t in re.split(r"[^a-zA-Z0-9]+", seller_clean) if len(t) > 2]
    best = unwrapped
    pg_rating: float | None = None
    pg_count: int | None = None
    pg_snip: str | None = None
    pg_price: float | None = None
    if serper_key:
        queries = (
            [f"site:{known_dom} {short_prod}".strip(), f"{known_dom} {short_prod}".strip()]
            if known_dom
            else [f'"{seller_clean}" {short_prod} India'.strip(), f"{seller_clean} {short_prod}".strip(), f"{seller_clean} India official".strip()]
        )
        try:
            async with httpx.AsyncClient(timeout=8) as client:
                for q in queries:
                    r = await client.post(
                        "https://google.serper.dev/search",
                        json={"q": q, "gl": "in", "hl": "en", "num": 5},
                        headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
                    )
                    if r.status_code != 200:
                        continue
                    for it in r.json().get("organic", []):
                        link = it.get("link") or ""
                        dom = _domain(link)
                        if not link.startswith("https://") or _is_google_url(link) or _is_excluded_link(dom):
                            continue
                        if (known_dom and known_dom in dom) or (seller_tokens and any(tok in dom for tok in seller_tokens)):
                            best = link
                            pg_rating = float(it["rating"]) if it.get("rating") is not None else None
                            pg_count = int(it["ratingCount"]) if it.get("ratingCount") is not None else None
                            pg_snip = (it.get("snippet") or "").strip() or None
                            pg_price = _parse_inr(it.get("price")) or _extract_rupee_price(
                                pg_snip or "", offer.price_inr * 0.25 if offer.price_inr else None, offer.price_inr * 4.0 if offer.price_inr else None
                            )
                            break
                        if best == unwrapped:
                            best = link
                            pg_rating = float(it["rating"]) if it.get("rating") is not None else None
                            pg_count = int(it["ratingCount"]) if it.get("ratingCount") is not None else None
                            pg_snip = (it.get("snippet") or "").strip() or None
                            pg_price = _parse_inr(it.get("price")) or _extract_rupee_price(
                                pg_snip or "", offer.price_inr * 0.25 if offer.price_inr else None, offer.price_inr * 4.0 if offer.price_inr else None
                            )
                    if not _is_google_url(best):
                        break
        except Exception as e:
            log.debug("Direct URL resolution failed for %s: %s", offer.seller, e)
    if _is_google_url(best) and known_dom:
        best = f"https://www.{known_dom}/search?q={quote_plus(short_prod)}"
    res = (best, pg_rating, pg_count, pg_snip, pg_price)
    _direct_url_cache[cache_key] = (time.time() + CACHE_SECONDS, res)
    return res


def _is_search_like_url(url: str) -> bool:
    if not url:
        return False
    p = urlparse(url)
    path = (p.path or "").lower()
    qs = (p.query or "").lower()
    return (
        "/search" in path
        or path.rstrip("/").endswith("/s")
        or any(k in qs for k in ("q=", "k=", "search=", "keyword="))
    )


def _offer_price_from_jsonld(off: dict) -> float | None:
    if not isinstance(off, dict):
        return None
    curr = str(off.get("priceCurrency") or "INR").upper()
    if curr and curr != "INR":
        return None
    sale_prices: list[float] = []
    regular_prices: list[float] = []

    p = _parse_inr(off.get("price") or off.get("lowPrice"))
    if p is not None and p >= 10:
        regular_prices.append(p)
    low = _parse_inr(off.get("lowPrice"))
    if low is not None and low >= 10:
        regular_prices.append(low)

    spec = off.get("priceSpecification")
    specs = spec if isinstance(spec, list) else ([spec] if isinstance(spec, dict) else [])
    for sp in specs:
        if not isinstance(sp, dict):
            continue
        sp_curr = str(sp.get("priceCurrency") or curr or "INR").upper()
        if sp_curr and sp_curr != "INR":
            continue
        ptype = str(sp.get("priceType") or "").lower()
        # Skip before-discount / MRP / strikethrough list prices.
        if "listprice" in ptype or "strikethrough" in ptype or "msrp" in ptype or "srp" in ptype:
            continue
        sp_p = _parse_inr(sp.get("price") or sp.get("minPrice"))
        if sp_p is not None and sp_p >= 10:
            if "saleprice" in ptype:
                sale_prices.append(sp_p)
            else:
                regular_prices.append(sp_p)

    if sale_prices:
        return min(sale_prices)
    if regular_prices:
        return min(regular_prices)
    return None


def _extract_page_ratings_and_reviews(html: str, source_domain: str, ref_price: float | None = None) -> tuple[float | None, float | None, int | None, list[dict]]:
    """Extract live price, aggregateRating, and customer reviews from JSON-LD or HTML microdata on a product page."""
    product_prices: list[tuple[int, float]] = []
    fallback_prices: list[float] = []
    product_ratings: list[tuple[float, int | None]] = []
    fallback_ratings: list[tuple[float, int | None]] = []
    reviews: list[dict] = []

    def _is_product_node(node: dict) -> bool:
        t = node.get("@type")
        if isinstance(t, list):
            return any(str(x).lower() == "product" for x in t)
        return str(t or "").lower() == "product"

    def _walk(node):
        if isinstance(node, list):
            for x in node:
                _walk(x)
            return
        if not isinstance(node, dict):
            return
        is_prod = _is_product_node(node)
        offers = node.get("offers")
        if isinstance(offers, dict):
            offers = [offers]
        if isinstance(offers, list):
            for off in offers:
                p = _offer_price_from_jsonld(off)
                if p is not None:
                    avail = str(off.get("availability") or "").lower()
                    in_stock = "instock" in avail or "limitedavailability" in avail
                    if is_prod:
                        product_prices.append((0 if in_stock else 1, p))
                    else:
                        fallback_prices.append(p)
        agg = node.get("aggregateRating")
        if isinstance(agg, dict):
            rv_parsed: float | None = None
            rc_parsed: int | None = None
            try:
                rv = float(agg.get("ratingValue"))
                best_r = float(agg.get("bestRating") or 5.0)
                if best_r > 5.0 and rv <= best_r:
                    rv = (rv / best_r) * 5.0
                if 0.5 <= rv <= 5.0:
                    rv_parsed = round(rv, 1)
            except (TypeError, ValueError):
                pass
            for ck in ("ratingCount", "reviewCount"):
                if rc_parsed is None and agg.get(ck) is not None:
                    try:
                        rc_parsed = int(re.sub(r"[^\d]", "", str(agg.get(ck))) or 0) or None
                    except ValueError:
                        pass
            if rv_parsed is not None:
                if is_prod:
                    product_ratings.append((rv_parsed, rc_parsed))
                else:
                    fallback_ratings.append((rv_parsed, rc_parsed))
        revs = node.get("review")
        if isinstance(revs, dict):
            revs = [revs]
        if isinstance(revs, list):
            for rv in revs:
                if not isinstance(rv, dict):
                    continue
                txt = " ".join(str(rv.get("reviewBody") or rv.get("description") or "").split())
                if len(txt) < 12:
                    continue
                auth = rv.get("author")
                author_name = auth.get("name") if isinstance(auth, dict) else (str(auth) if auth else "Verified Buyer")
                r_val = None
                rr = rv.get("reviewRating")
                if isinstance(rr, dict) and rr.get("ratingValue") is not None:
                    try:
                        val = float(rr.get("ratingValue"))
                        if 0.5 <= val <= 5.0:
                            r_val = val
                    except (TypeError, ValueError):
                        pass
                reviews.append({
                    "author": (author_name or "Verified Buyer")[:50],
                    "rating": r_val,
                    "text": txt,
                    "date": str(rv.get("datePublished") or "")[:24] or None,
                    "source": source_domain,
                })
        for v in node.values():
            if isinstance(v, (dict, list)):
                _walk(v)

    for raw_json in re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, flags=re.I | re.S):
        try:
            parsed = json.loads(raw_json.strip())
            _walk(parsed)
        except Exception:
            continue

    page_price: float | None = None
    plausible_prod = [(s, p) for s, p in product_prices if _is_plausible_price(p, ref_price)]
    if plausible_prod:
        # Prefer in-stock offers, then the lowest plausible (after-discount) price.
        plausible_prod.sort(key=lambda x: (x[0], x[1]))
        page_price = plausible_prod[0][1]
    else:
        plausible_fb = [p for p in fallback_prices if _is_plausible_price(p, ref_price)]
        if plausible_fb:
            page_price = min(plausible_fb)

    page_rating: float | None = None
    page_count: int | None = None
    if product_ratings:
        with_count = [x for x in product_ratings if x[1] is not None]
        page_rating, page_count = (with_count[0] if with_count else product_ratings[0])
    elif fallback_ratings:
        with_count = [x for x in fallback_ratings if x[1] is not None]
        page_rating, page_count = (with_count[0] if with_count else fallback_ratings[0])

    # Check HTML microdata (itemprop="aggregateRating") when JSON-LD didn't provide a rating.
    if page_rating is None or page_count is None:
        agg_blocks = re.findall(r'itemprop=["\']aggregateRating["\'][^>]*>(.{0,600})', html, flags=re.I | re.S)
        search_scope = agg_blocks[0] if agg_blocks else html
        if page_rating is None:
            for pat in (
                r'itemprop=["\']ratingValue["\'][^>]+content=["\']([^"\']+)["\']',
                r'content=["\']([^"\']+)["\'][^>]+itemprop=["\']ratingValue["\']',
                r'itemprop=["\']ratingValue["\'][^>]*>\s*(\d(?:\.\d{1,2})?)\s*<',
            ):
                m = re.search(pat, search_scope, flags=re.I)
                if m:
                    try:
                        rv = float(m.group(1))
                        if 0.5 <= rv <= 5.0:
                            page_rating = round(rv, 1)
                            break
                    except ValueError:
                        pass
        if page_count is None:
            for pat in (
                r'itemprop=["\'](?:ratingCount|reviewCount)["\'][^>]+content=["\']([^"\']+)["\']',
                r'content=["\']([^"\']+)["\'][^>]+itemprop=["\'](?:ratingCount|reviewCount)["\']',
                r'itemprop=["\'](?:ratingCount|reviewCount)["\'][^>]*>\s*([\d,]+)\s*<',
            ):
                m = re.search(pat, search_scope, flags=re.I)
                if m:
                    try:
                        c = int(m.group(1).replace(",", ""))
                        if c > 0:
                            page_count = c
                            break
                    except ValueError:
                        pass

    if page_price is None:
        meta_prices: list[float] = []
        # Check explicit sale_price meta tags first, then regular price meta tags.
        for pat in (
            r'<meta[^>]+property=["\'](?:product|og):sale_price:amount["\'][^>]+content=["\']([^"\']+)["\']',
            r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\'](?:product|og):sale_price:amount["\']',
            r'<meta[^>]+property=["\'](?:product|og):price:amount["\'][^>]+content=["\']([^"\']+)["\']',
            r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\'](?:product|og):price:amount["\']',
            r'<meta[^>]+name=["\']twitter:data1["\'][^>]+content=["\']([^"\']+)["\']',
            r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']twitter:data1["\']',
            r'itemprop=["\']price["\'][^>]+content=["\']([^"\']+)["\']',
        ):
            for m in re.finditer(pat, html, flags=re.I):
                p = _parse_inr(m.group(1))
                if _is_plausible_price(p, ref_price):
                    meta_prices.append(p)
            if meta_prices:
                break
        if meta_prices:
            page_price = min(meta_prices)

    # Check Next.js __NEXT_DATA__ JSON for product rating, review count, and after-discount price when JSON-LD is missing.
    if page_price is None or page_rating is None or page_count is None:
        next_m = re.search(r'<script[^>]+id=["\']__NEXT_DATA__["\'][^>]*>(.*?)</script>', html, flags=re.I | re.S)
        if next_m:
            try:
                next_json = json.loads(next_m.group(1).strip())
                next_discount_prices: list[float] = []
                next_ratings_with_count: list[tuple[float, int]] = []
                next_ratings_only: list[float] = []
                review_item_keys = {"reviewBody", "comment", "reviewerName", "userName", "author", "reviewText"}

                def _walk_next(node):
                    nonlocal page_count
                    if isinstance(node, list):
                        for x in node[:20]:
                            _walk_next(x)
                        return
                    if not isinstance(node, dict):
                        return
                    if not review_item_keys.intersection(node.keys()):
                        rk_val: float | None = None
                        for rk in ("averageRating", "avgRating", "overallRating", "productRating", "ratingValue"):
                            if node.get(rk) is not None:
                                try:
                                    rv = float(node[rk])
                                    if 0.5 <= rv <= 5.0:
                                        rk_val = round(rv, 1)
                                        break
                                except (TypeError, ValueError):
                                    pass
                        ck_val: int | None = None
                        for ck in ("reviewCount", "ratingCount", "totalReviews", "numReviews", "totalRatings"):
                            if node.get(ck) is not None:
                                try:
                                    c = int(re.sub(r"[^\d]", "", str(node[ck])) or 0)
                                    if c > 0:
                                        ck_val = c
                                        break
                                except ValueError:
                                    pass
                        if rk_val is not None:
                            if ck_val is not None:
                                next_ratings_with_count.append((rk_val, ck_val))
                            else:
                                next_ratings_only.append(rk_val)
                        elif ck_val is not None and page_count is None:
                            page_count = ck_val
                    if page_price is None:
                        for pk in ("discountedPrice", "salePrice", "offerPrice", "finalPrice", "sellingPrice"):
                            if node.get(pk) is not None:
                                p = _parse_inr(node[pk])
                                if _is_plausible_price(p, ref_price):
                                    next_discount_prices.append(p)
                    for v in node.values():
                        if isinstance(v, (dict, list)):
                            _walk_next(v)

                _walk_next(next_json)
                if page_rating is None:
                    if next_ratings_with_count:
                        page_rating, page_count = next_ratings_with_count[0]
                    elif next_ratings_only:
                        page_rating = next_ratings_only[0]
                if page_price is None and next_discount_prices:
                    page_price = min(next_discount_prices)
            except Exception:
                pass

    # Check common review widget HTML attributes (Judge.me, Yotpo, Okendo, Stamped) when ratings are still missing.
    if page_rating is None:
        m = re.search(r'data-average-rating=["\'](\d(?:\.\d{1,2})?)["\']', html, flags=re.I)
        if not m:
            widget_m = re.search(
                r'class=["\'][^"\']*(?:jdgm-prev-badge|jdgm-rev-widg__summary-stars|yotpo-bottomline|aggregate-rating|rating-summary)[^"\']*["\'][^>]*',
                html,
                flags=re.I,
            )
            if widget_m:
                m = re.search(r'data-(?:score|rating)=["\'](\d(?:\.\d{1,2})?)["\']', widget_m.group(0), flags=re.I)
        if m:
            try:
                rv = float(m.group(1))
                if 0.5 <= rv <= 5.0:
                    page_rating = round(rv, 1)
            except ValueError:
                pass
    if page_count is None:
        m = re.search(r'data-(?:number-of-reviews|review-count|rating-count)=["\'](\d[\d,]*)["\']', html, flags=re.I)
        if m:
            try:
                c = int(m.group(1).replace(",", ""))
                if c > 0:
                    page_count = c
            except ValueError:
                pass

    if not reviews:
        for pat in (
            r'itemprop=["\']reviewBody["\'][^>]*>(.*?)</',
            r'class=["\'][^"\']*jdgm-rev__body[^"\']*["\'][^>]*>(.*?)</div>',
        ):
            for m in re.findall(pat, html, flags=re.I | re.S)[:5]:
                clean = " ".join(re.sub(r"<[^>]+>", " ", m).split())
                if len(clean) >= 15:
                    reviews.append({
                        "author": "Customer",
                        "rating": None,
                        "text": clean,
                        "source": source_domain,
                    })
            if reviews:
                break
    # Final conservative visible-text fallbacks (e.g. ubuy.co.in renders "INR 4358" and "4.2 rating").
    if page_price is None:
        visible_html = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", html, flags=re.I | re.S)
        visible_txt = " ".join(re.sub(r"<[^>]+>", " ", visible_html).split())
        inferred_price = _extract_rupee_price(visible_txt[:25000], ref_price, ref_price)
        if _is_plausible_price(inferred_price, ref_price):
            page_price = inferred_price
    if page_rating is None:
        visible_html = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", html, flags=re.I | re.S)
        visible_txt = " ".join(re.sub(r"<[^>]+>", " ", visible_html).split())
        m = re.search(r"\b([1-4](?:\.\d)|5(?:\.0)?)\s*(?:rating\b|out\s+of\s+5\b|/\s*5\b)", visible_txt[:25000], flags=re.I)
        if m:
            try:
                rv = float(m.group(1))
                if 1.0 <= rv <= 5.0:
                    page_rating = round(rv, 1)
            except ValueError:
                pass
    return page_price, page_rating, page_count, reviews[:6]


_BAD_PRICE_CTX_RE = re.compile(
    r"\b(emi|per\s*month|/\s*mo|monthly|cashback|coupon|voucher|wallet|shipping|delivery|extra\s*off|flat\s*off|you\s*save|save\s+|discount\s+of|min\.?\s*order|above\s+)\b",
    re.I,
)


def _is_plausible_price(val: float | None, ref_price: float | None) -> bool:
    if val is None or val < 10:
        return False
    if ref_price is not None and ref_price >= 50:
        if val < ref_price * 0.35 or val > ref_price * 3.0:
            return False
    return True


def _extract_html_sale_price(html: str, ref_price: float | None = None) -> float | None:
    """Extract an explicit after-discount/sale INR price from visible HTML when themes put MRP in JSON-LD."""
    if not html:
        return None
    prices: list[float] = []
    # Require explicit currency symbol (₹ / Rs / INR) so percentages or EMI months like "12" never match.
    for m in re.finditer(
        r"(?:sale\s*price|offer\s*price|deal\s*price|discounted\s*price|special\s*price|selling\s*price|our\s*price)"
        r"[^\d₹]{0,30}(?:₹|Rs\.?|INR)\s*([\d,]+(?:\.\d{1,2})?)",
        html,
        flags=re.I,
    ):
        val = _parse_inr(m.group(1))
        if _is_plausible_price(val, ref_price):
            prices.append(val)
    # Common Shopify / WooCommerce / Indian e-commerce sale price elements (must contain explicit currency).
    for pat in (
        r'class=["\'][^"\']*(?:price-item--sale|product__price--sale|sale[-_]price|offer[-_]price|special[-_]price|final[-_]price|selling[-_]price|discounted[-_]price)[^"\']*["\'][^>]*>(?:\s*<[^>]+>)*\s*(?:₹|Rs\.?|INR)\s*([\d,]+(?:\.\d{1,2})?)',
        r'data-(?:sale-price|offer-price|discounted-price|final-price)=["\'](?:₹|Rs\.?|INR)\s*([\d,]+(?:\.\d{1,2})?)["\']',
    ):
        for m in re.finditer(pat, html, flags=re.I):
            val = _parse_inr(m.group(1))
            if _is_plausible_price(val, ref_price):
                prices.append(val)
    return min(prices) if prices else None


async def _try_shopify_price(client: httpx.AsyncClient, url: str) -> float | None:
    """Fetch exact live INR after-discount variant price from Shopify's /products/<handle>.json endpoint."""
    parsed = urlparse(url)
    path = parsed.path or ""
    if "/products/" not in path or path.endswith(".json"):
        return None
    json_url = f"{parsed.scheme}://{parsed.netloc}{path.rstrip('/')}.json"
    try:
        r = await client.get(json_url)
        if r.status_code == 200 and "json" in (r.headers.get("content-type") or "").lower():
            prod = r.json().get("product") or {}
            variants = prod.get("variants") or []
            # If the link pins a specific Shopify ?variant=<id>, match that exact variant's after-discount price.
            qs_variant = (parse_qs(parsed.query).get("variant") or [None])[0]
            if qs_variant:
                for v in variants:
                    if str(v.get("id")) == str(qs_variant):
                        vp = _parse_inr(v.get("price"))
                        if vp is not None and vp >= 10:
                            return vp
            # Otherwise pick the lowest selling (after-discount) price, ignoring compare_at_price.
            avail_prices: list[float] = []
            all_prices: list[float] = []
            for v in variants:
                p = _parse_inr(v.get("price"))
                if p is None or p < 10:
                    continue
                all_prices.append(p)
                if v.get("available") is not False:
                    avail_prices.append(p)
            if avail_prices:
                return min(avail_prices)
            if all_prices:
                return min(all_prices)
    except Exception:
        pass
    return None


async def _scrape_page_reviews(url: str, ref_price: float | None = None) -> tuple[float | None, float | None, int | None, list[dict]]:
    """Fetch a vendor's product page and pull its live price, rating, and customer reviews."""
    dom = _domain(url)
    if not url.startswith("https://") or _is_google_url(url) or _is_excluded_domain(dom) or _is_search_like_url(url):
        return None, None, None, []
    hit = _page_review_cache.get(url)
    if hit and hit[0] > time.time():
        return hit[1]
    res: tuple[float | None, float | None, int | None, list[dict]] = (None, None, None, [])
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "en-IN,en;q=0.9",
            "Upgrade-Insecure-Requests": "1",
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "none",
        }
        async with httpx.AsyncClient(timeout=8, follow_redirects=True, headers=headers) as client:
            r = await client.get(url)
            ctype = (r.headers.get("content-type") or "").lower()
            if r.status_code == 200 and ("html" in ctype or not ctype):
                final_url = str(r.url)
                final_dom = _domain(final_url) or dom
                html_chunk = r.text[:2_000_000]
                pg_price, pg_rating, pg_count, pg_revs = _extract_page_ratings_and_reviews(html_chunk, final_dom, ref_price=ref_price)
                candidates_price: list[float] = []
                if _is_plausible_price(pg_price, ref_price):
                    candidates_price.append(pg_price)
                shopify_price = await _try_shopify_price(client, final_url)
                if _is_plausible_price(shopify_price, ref_price):
                    candidates_price.append(shopify_price)
                sale_price = _extract_html_sale_price(html_chunk, ref_price=ref_price)
                if _is_plausible_price(sale_price, ref_price):
                    if not candidates_price or (0.35 * min(candidates_price) <= sale_price <= max(candidates_price)):
                        candidates_price.append(sale_price)
                if candidates_price:
                    pg_price = min(candidates_price)
                res = (pg_price, pg_rating, pg_count, pg_revs)
    except Exception as e:
        log.info("Page live-sync fetch failed for %s: %s", dom, e)
    _page_review_cache[url] = (time.time() + CACHE_SECONDS, res)
    return res


async def _fetch_website_reviews(offer: Offer, fallback_query: str) -> list[dict]:
    """Fetch customer reviews for an online offer from its respective website via Google Search."""
    if offer.review_highlights:
        return [
            {"author": f"{offer.seller} reviewer", "rating": offer.rating, "text": h, "source": _domain(offer.url)}
            for h in offer.review_highlights if isinstance(h, str) and len(h.strip()) >= 12
        ]
    domain = _domain(offer.url)
    short_prod = _short_product_terms(offer.product) or _short_product_terms(fallback_query)
    cache_key = f"{domain}|{short_prod}".lower()
    hit = _site_review_cache.get(cache_key)
    if hit and hit[0] > time.time():
        return list(hit[1])

    reviews: list[dict] = []
    serper_key = os.getenv("SERPER_API_KEY", "")
    serpapi_key = os.getenv("SERPAPI_API_KEY", "")
    try:
        async with httpx.AsyncClient(timeout=8) as client:
            if serper_key and domain:
                q = f"site:{domain} {short_prod} reviews".strip()
                r = await client.post(
                    "https://google.serper.dev/search",
                    json={"q": q, "gl": "in", "hl": "en", "num": 6},
                    headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
                )
                if r.status_code == 200:
                    for it in r.json().get("organic", []):
                        snip = (it.get("snippet") or "").strip()
                        if len(snip) < 15:
                            continue
                        reviews.append({
                            "author": f"{offer.seller} customer",
                            "rating": it.get("rating"),
                            "text": snip,
                            "date": it.get("date"),
                            "source": domain,
                        })
                if len(reviews) < 2:
                    fb_q = f'"{offer.seller}" {short_prod} reviews India -site:trustpilot.com -site:mouthshut.com'.strip()
                    r2 = await client.post(
                        "https://google.serper.dev/search",
                        json={"q": fb_q, "gl": "in", "hl": "en", "num": 5},
                        headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
                    )
                    if r2.status_code == 200:
                        for it in r2.json().get("organic", []):
                            snip = (it.get("snippet") or "").strip()
                            if len(snip) < 15:
                                continue
                            reviews.append({
                                "author": f"{offer.seller} reviewer",
                                "rating": it.get("rating"),
                                "text": snip,
                                "date": it.get("date"),
                                "source": _domain(it.get("link") or "") or domain,
                            })
            elif serpapi_key and domain:
                q = f"site:{domain} {short_prod} reviews".strip()
                r = await client.get(
                    "https://serpapi.com/search.json",
                    params={"engine": "google", "q": q, "gl": "in", "hl": "en", "num": 6, "api_key": serpapi_key},
                )
                if r.status_code == 200:
                    for it in r.json().get("organic_results", []):
                        snip = (it.get("snippet") or "").strip()
                        if len(snip) < 15:
                            continue
                        rich = (it.get("rich_snippet") or {}).get("top", {}).get("detected_extensions", {})
                        reviews.append({
                            "author": f"{offer.seller} customer",
                            "rating": rich.get("rating"),
                            "text": snip,
                            "source": domain,
                        })
    except Exception as e:
        log.debug("Website review lookup failed for %s: %s", domain, e)

    _site_review_cache[cache_key] = (time.time() + CACHE_SECONDS, reviews)
    return reviews


def _apply_offer_review_analysis(offer: Offer, raw_reviews: list[dict]) -> None:
    analysis = analyze_reviews(raw_reviews, overall_rating=offer.rating, rating_count=offer.rating_count)
    offer.score = analysis["review_score"]
    offer.review_sentiment = analysis["review_sentiment"]
    offer.review_summary = analysis["review_summary"]
    offer.review_pros = analysis["review_pros"]
    offer.review_cons = analysis["review_cons"]
    offer.reviews = analysis["reviews"]
    offer.reviews_analyzed = analysis["reviews_analyzed"]


async def _enrich_and_finalize(raw_offers: list[Offer], provider: str, searched: int, dropped: int,
                               n: int, fallback_query: str = "", note: str | None = None, status: str = "ok") -> dict:
    deduped: list[Offer] = []
    seen: set[tuple[str, int]] = set()
    for o in raw_offers:
        o.url = _unwrap_google_redirect(o.url)
        if not o.url.startswith("https://") or o.price_inr <= 0:
            continue
        dom_key = o.seller.lower() if _is_google_url(o.url) else _domain(o.url)
        k = (dom_key, round(o.price_inr))
        if k in seen:
            continue
        seen.add(k)
        if o.rating is not None and (o.rating < 0 or o.rating > 5):
            o.rating = None
        o.score = _rating_score(o.rating, o.rating_count)
        deduped.append(o)

    cand_price = sorted(deduped, key=lambda o: o.price_inr)[:n]
    cand_rating = sorted(
        deduped,
        key=lambda o: (o.score, o.rating or 0.0, o.rating_count or 0, -o.price_inr),
        reverse=True,
    )[:n]
    candidates: list[Offer] = []
    seen_ids: set[int] = set()
    for o in cand_price + cand_rating:
        if id(o) not in seen_ids:
            seen_ids.add(id(o))
            candidates.append(o)

    if status == "ok" and candidates:
        for o in candidates:
            if o.price_source is None:
                o.price_source = "google_shopping"
            if o.rating_source is None and o.rating is not None:
                o.rating_source = "google_shopping"

        google_cands = [o for o in candidates if _is_google_url(o.url)]
        if google_cands:
            sem = asyncio.Semaphore(8)

            async def _res(off: Offer):
                async with sem:
                    return await _resolve_direct_url(off, fallback_query)

            resolved = await asyncio.gather(*(_res(o) for o in google_cands))
            for o, (direct_url, sn_rating, sn_count, sn_text, sn_price) in zip(google_cands, resolved):
                o.url = direct_url
                if sn_price is not None and sn_price >= 10 and not _is_search_like_url(direct_url):
                    o.price_inr = sn_price
                    o.price_source = "search_snippet"
                if sn_rating is not None and not _is_search_like_url(direct_url):
                    o.rating = sn_rating
                    o.rating_source = "search_snippet"
                    if sn_count is not None:
                        o.rating_count = sn_count
                    o.score = _rating_score(o.rating, o.rating_count)
                elif o.rating_count is None and sn_count is not None and not _is_search_like_url(direct_url):
                    o.rating_count = sn_count
                    o.score = _rating_score(o.rating, o.rating_count)
                if sn_text and len(sn_text) >= 15 and o.reviews_analyzed == 0:
                    _apply_offer_review_analysis(o, [{
                        "author": f"{o.seller} page",
                        "rating": o.rating,
                        "text": sn_text,
                        "source": _domain(direct_url),
                    }])

        to_scrape = [
            o for o in candidates
            if not _is_google_url(o.url)
            and not _is_search_like_url(o.url)
            and not _is_excluded_domain(_domain(o.url))
        ]
        sem_scrape = asyncio.Semaphore(10)

        async def _scrape_one(url: str, ref_p: float | None):
            async with sem_scrape:
                return await _scrape_page_reviews(url, ref_price=ref_p)

        page_results = await asyncio.gather(*(_scrape_one(o.url, o.price_inr) for o in to_scrape))
        for o, (pg_price, pg_rating, pg_count, pg_revs) in zip(to_scrape, page_results):
            if _is_plausible_price(pg_price, o.price_inr):
                o.price_inr = pg_price
                o.price_verified = True
                o.price_source = "live_page"
            if pg_rating is not None:
                o.rating = pg_rating
                o.rating_verified = True
                o.rating_source = "live_page"
                o.rating_count = pg_count
                o.score = _rating_score(o.rating, o.rating_count)
            elif pg_count is not None and o.rating is not None:
                o.rating_count = pg_count
                o.score = _rating_score(o.rating, o.rating_count)
            if pg_revs:
                _apply_offer_review_analysis(o, pg_revs)

    # Fall back to Google site search for tied candidates whose product page didn't expose reviews directly.
    score_counts = Counter(o.score for o in candidates if o.score > 0)
    rating_counts = Counter(round(o.rating, 2) for o in candidates if o.rating is not None)
    tied_offers = [
        o for o in candidates
        if o.reviews_analyzed == 0 and (
            (o.score > 0 and score_counts[o.score] > 1)
            or (o.rating is not None and rating_counts[round(o.rating, 2)] > 1)
        )
    ][:8]
    if status == "ok" and tied_offers:
        rev_lists = await asyncio.gather(*(_fetch_website_reviews(o, fallback_query) for o in tied_offers))
        for o, raw_revs in zip(tied_offers, rev_lists):
            _apply_offer_review_analysis(o, raw_revs)

    direct_offers: list[Offer] = []
    seen_final: set[tuple[str, int]] = set()
    for o in deduped:
        if _is_google_url(o.url):
            continue
        k = (_domain(o.url), round(o.price_inr))
        if k in seen_final:
            continue
        seen_final.add(k)
        direct_offers.append(o)

    by_price = sorted(direct_offers, key=lambda o: (o.price_inr, -o.score))[:n]
    by_rating = sorted(
        direct_offers,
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
        f"Do a Google search for current online prices, seller/product ratings, and actual customer reviews "
        f"on the respective seller websites in India for: "
        f"{subcategory} (category: {category}){loc_hint}.\n"
        f"Return ONLY a JSON object with an 'offers' array of up to 10 listings from Indian online sellers "
        f"(e.g. Flipkart, Croma, Reliance Digital, Vijay Sales, Tata CLiQ, brand stores). "
        f"Each item must have: seller (string), product (string), price_inr (number), "
        f"rating (number 1-5 or null), rating_count (integer or null), "
        f"review_highlights (array of 1-3 short customer review findings from that seller website), "
        f"url (exact https URL from search results), note (string or null)."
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
    return await _enrich_and_finalize(offers, "gemini_google_search", len(found_urls), dropped, n, subcategory)


async def _search_serper(subcategory: str, category: str, city: str | None, n: int) -> dict:
    api_key = os.getenv("SERPER_API_KEY", "")
    q = f"{subcategory} price India"
    payload = {"q": q, "gl": "in", "hl": "en", "num": 50}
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
    return await _enrich_and_finalize(offers, "serper", len(items), 0, n, subcategory)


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
    return await _enrich_and_finalize(offers, "serpapi", len(items), 0, n, subcategory)


def demo_offers(subcategory: str, category: str, city: str | None, n: int = 50) -> dict:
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
    sample_revs = [
        ("Genuine original product, well packed and fast delivery.", 5),
        ("Good quality and value for money, smooth installation.", 4),
        ("Product works great though delivery took an extra day.", 4),
    ]
    variants = ["Standard Edition", "Pro Series", "Value Pack", "2026 Model", "Plus Edition", "Smart Edition", "Classic Edition", "Essential Pack"]
    base_price = rng.choice([2499, 4999, 9999, 15999, 24999, 39999, 54999])
    offers: list[Offer] = []
    for v in variants:
        for seller, url in sellers:
            if len(offers) >= n:
                break
            price = round(base_price * rng.uniform(0.84, 1.22) / 10) * 10 - 1
            rating = round(rng.uniform(3.7, 4.9), 1)
            count = rng.randint(45, 4200)
            o = Offer(
                seller=f"{seller} (DEMO)",
                product=f"{subcategory} — {v}",
                price_inr=float(price),
                url=url,
                rating=rating,
                rating_count=count,
                note="Fictional DEMO price, rating & reviews",
                demo=True,
            )
            _apply_offer_review_analysis(
                o,
                [{"author": "Demo Buyer", "rating": r, "text": t, "source": _domain(url)} for t, r in sample_revs],
            )
            offers.append(o)
    note = (
        "No live Google search key configured (set GEMINI_API_KEY, SERPER_API_KEY, or "
        "SERPAPI_API_KEY for live Google search). Showing fictional DEMO online vendors."
    )
    by_price = sorted(offers, key=lambda o: (o.price_inr, -o.score))[:n]
    by_rating = sorted(offers, key=lambda o: (o.score, o.rating or 0.0, o.rating_count or 0, -o.price_inr), reverse=True)[:n]
    return {
        "status": "demo",
        "provider": "demo",
        "searched": 0,
        "dropped": 0,
        "note": note,
        "offers": [o.model_dump() for o in by_price],
        "top_by_price": [o.model_dump() for o in by_price],
        "top_by_rating": [o.model_dump() for o in by_rating],
    }


_BULK_FOOD_KEYWORDS = (
    "grocer", "food", "pantry", "staple", "lentil", "dal", "pulse", "rice", "grain",
    "wheat", "flour", "atta", "spice", "masala", "nut", "dry fruit", "seed", "bean",
    "sugar", "salt", "tea", "coffee", "fruit", "vegetable", "herb", "oats", "millet",
)
_PACKAGED_HINTS = ("packet", "pouch", "packaging", "packed", "wrapper", "carton", "pack of", "sealed bag", "box pack")


def _loose_image_query(query: str, category: str | None = None) -> str:
    q = " ".join((query or "").split())
    combined = f"{category or ''} {q}".lower()
    if any(kw in combined for kw in _BULK_FOOD_KEYWORDS):
        return f"{q} loose unpackaged -packet -pouch -packaging -box -bag"
    return f"{q} unpackaged product -packaging -box -carton"


def _is_packaged(item: dict) -> bool:
    txt = f"{item.get('title') or ''} {item.get('imageUrl') or ''} {item.get('thumbnail') or ''}".lower()
    return any(h in txt for h in _PACKAGED_HINTS)


async def google_image_urls(query: str, limit: int = 40, category: str | None = None) -> list[str]:
    """Return unique loose/unpackaged product image URLs from Google Images (cached 6h)."""
    q = " ".join((query or "").split())
    if not q:
        return []
    loose_q = _loose_image_query(q, category)
    key = loose_q.lower()
    hit = _img_cache.get(key)
    if hit and hit[0] > time.time():
        return list(hit[1])

    clean_urls: list[str] = []
    fallback_urls: list[str] = []
    seen: set[str] = set()
    serper_key = os.getenv("SERPER_API_KEY", "")
    serpapi_key = os.getenv("SERPAPI_API_KEY", "")
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            if serper_key:
                r = await client.post(
                    "https://google.serper.dev/images",
                    json={"q": loose_q, "gl": "in", "hl": "en", "num": max(15, limit)},
                    headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
                )
                if r.status_code == 200:
                    for it in r.json().get("images", []):
                        cand = it.get("thumbnailUrl") or it.get("imageUrl")
                        if isinstance(cand, str) and cand.startswith("https://") and cand not in seen:
                            seen.add(cand)
                            if _is_packaged(it):
                                fallback_urls.append(cand)
                            else:
                                clean_urls.append(cand)
            elif serpapi_key:
                r = await client.get(
                    "https://serpapi.com/search.json",
                    params={"engine": "google_images", "q": loose_q, "gl": "in", "hl": "en", "api_key": serpapi_key},
                )
                if r.status_code == 200:
                    for it in r.json().get("images_results", []):
                        cand = it.get("thumbnail") or it.get("original")
                        if isinstance(cand, str) and cand.startswith("https://") and cand not in seen:
                            seen.add(cand)
                            if _is_packaged(it):
                                fallback_urls.append(cand)
                            else:
                                clean_urls.append(cand)
    except Exception as e:
        log.debug("Google Images lookup failed for %r: %s", loose_q, e)

    urls = clean_urls + fallback_urls
    _img_cache[key] = (time.time() + CACHE_SECONDS, urls)
    return list(urls)


async def _fill_missing_images(result: dict, fallback_query: str, category: str | None = None) -> None:
    """Use vendor images first; fill any missing or duplicate offer images with unique loose Google Images URLs."""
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
    pool = await google_image_urls(fallback_query, limit=40, category=category)
    for o in need_img:
        picked = next((u for u in pool if u not in used), None)
        if picked:
            used.add(picked)
            o["image"] = picked


async def find_prices(subcategory: str, category: str, city: str | None, n: int = 50) -> dict:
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
        await _fill_missing_images(result, subcategory, category=category)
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


_PROMO_WORDS_RE = re.compile(r"\b(off|discount|save|cashback|delivery|shipping|free above|min\.? order|coupon)\b", re.I)
_SALE_PREFIX_RE = re.compile(r"(?:sale|offer|deal|discounted|special|selling|our|now)\s*(?:price)?\s*[:\-]?\s*$", re.I)
_REG_PREFIX_RE = re.compile(r"(?:regular\s*price|mrp|m\.r\.p\.?|list\s*price|original\s*price|was)\s*[:\-]?\s*$", re.I)


def _extract_rupee_price(text: str, ref_min: float | None, ref_max: float | None) -> float | None:
    if not text:
        return None
    sale_vals: list[float] = []
    other_vals: list[float] = []
    reg_vals: list[float] = []
    for m in re.finditer(r"(?:₹|Rs\.?|INR)\s*([\d,]+(?:\.\d{1,2})?)", text, flags=re.I):
        start, end = m.span()
        before = text[max(0, start - 26):start]
        after = text[end:min(len(text), end + 18)]
        # Skip promo/savings/shipping amounts right next to this number (avoid "Save 30%" polluting a valid sale price before it).
        if _PROMO_WORDS_RE.search(before[-18:]) or _BAD_PRICE_CTX_RE.search(before[-24:]) or re.match(r"\s*(?:off|discount|cashback|coupon|/?\s*mo(?:nth)?|emi)\b", after, flags=re.I):
            continue
        val = _parse_inr(m.group(1))
        if val is None or val < 10:
            continue
        if ref_min is not None and ref_max is not None:
            if val < ref_min * 0.35 or val > ref_max * 3.0:
                continue
        if _SALE_PREFIX_RE.search(before):
            sale_vals.append(val)
        elif _REG_PREFIX_RE.search(before):
            reg_vals.append(val)
        else:
            other_vals.append(val)
    if sale_vals:
        return min(sale_vals)
    if other_vals:
        return min(other_vals)
    if reg_vals:
        return min(reg_vals)
    return None


async def lookup_store_prices(stores: list[dict], product_query: str, offers: list[dict]) -> dict[int, float]:
    """Resolve actual product prices (INR) for physical stores from matched online offers or store websites."""
    if not stores:
        return {}
    sorted_offers = sorted((o for o in offers if o.get("price_inr")), key=lambda o: float(o["price_inr"]))
    prices = sorted(float(o["price_inr"]) for o in sorted_offers)
    median_p = prices[len(prices) // 2] if prices else None
    ref_min = median_p
    ref_max = median_p

    out: dict[int, float] = {}
    need_lookup: list[tuple[int, str, str, str]] = []
    short_prod = _short_product_terms(product_query, 6)
    social_skip = {"facebook.com", "instagram.com", "youtube.com", "twitter.com", "x.com", "linkedin.com"}

    for idx, s in enumerate(stores):
        raw_name = (s.get("name") or "").strip()
        clean_name = re.split(r"\s[-|,]\s", raw_name)[0].strip()
        clean_name = re.sub(r"\s*\(DEMO\)", "", clean_name, flags=re.I).strip()
        name_low = clean_name.lower()
        web = s.get("website") or ""
        store_dom = _domain(web) if web.startswith("https://") else ""
        if _is_google_url(web) or store_dom in social_skip:
            store_dom = ""

        matched_price: float | None = None
        for o in sorted_offers:
            o_dom = _domain(o.get("url") or "")
            o_seller = re.sub(r"\s*\(DEMO\)", "", (o.get("seller") or ""), flags=re.I).strip().lower()
            if store_dom and o_dom and store_dom == o_dom:
                matched_price = float(o["price_inr"])
                break
            if len(o_seller) >= 4 and len(name_low) >= 4 and (o_seller in name_low or name_low in o_seller):
                matched_price = float(o["price_inr"])
                break
        if matched_price is not None:
            out[idx] = matched_price
        else:
            need_lookup.append((idx, clean_name, store_dom, short_prod))

    serper_key = os.getenv("SERPER_API_KEY", "")
    if not serper_key or not need_lookup:
        return out

    sem = asyncio.Semaphore(6)

    async def _fetch_one(idx: int, name: str, dom: str, prod: str) -> tuple[int, float | None]:
        cache_key = f"{dom or name}|{prod}".lower()
        hit = _store_price_cache.get(cache_key)
        if hit and hit[0] > time.time():
            return idx, hit[1]
        q = f"site:{dom} {prod} price".strip() if dom else f'"{name}" {prod} price ₹ India'.strip()
        found: float | None = None
        try:
            async with sem:
                async with httpx.AsyncClient(timeout=7) as client:
                    r = await client.post(
                        "https://google.serper.dev/search",
                        json={"q": q, "gl": "in", "hl": "en", "num": 4},
                        headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
                    )
            if r.status_code == 200:
                for it in r.json().get("organic", []):
                    p = _parse_inr(it.get("price")) or _extract_rupee_price(
                        f"{it.get('title') or ''} {it.get('snippet') or ''}", ref_min, ref_max
                    )
                    if p is not None:
                        found = p
                        break
        except Exception as e:
            log.debug("Store price lookup failed for %s: %s", name, e)
        _store_price_cache[cache_key] = (time.time() + CACHE_SECONDS, found)
        return idx, found

    results = await asyncio.gather(*(_fetch_one(i, nm, dm, pr) for i, nm, dm, pr in need_lookup[:10]))
    for idx, p in results:
        if p is not None:
            out[idx] = p
    return out


def _unavailable(note: str) -> dict:
    return {
        "status": "unavailable",
        "provider": configured_provider() or "none",
        "note": note,
        "offers": [],
        "top_by_price": [],
        "top_by_rating": [],
    }
