"""Shops that sell a product, with their Google ratings and reviews, from Google's Places API.

Uses Text Search (New): POST https://places.googleapis.com/v1/places:searchText
or Serper.dev Places + Reviews when SERPER_API_KEY is configured.
It finds businesses (shops, dealers, showrooms) on Google Maps and returns their
Google rating, number of ratings, customer reviews, address, phone, website and Maps link.

Settings (environment variables):
  GOOGLE_MAPS_API_KEY     key from Google Cloud Console with "Places API (New)" enabled
  GOOGLE_PLACES_API_BASE  default https://places.googleapis.com
  SERPER_API_KEY          Serper.dev API key (used if GOOGLE_MAPS_API_KEY is unset)

Google's terms: show the results with Google attribution and a link to Google Maps
(the page does both), and don't store Places content long term. Results are kept
in memory for at most 1 hour, never written to disk.
"""
from __future__ import annotations

import asyncio
from collections import Counter
import logging
import os
import time

import httpx
from pydantic import BaseModel, Field

from ..review_analyzer import analyze_reviews, bayesian_score

log = logging.getLogger(__name__)

API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")
API_BASE = os.getenv("GOOGLE_PLACES_API_BASE", "https://places.googleapis.com").rstrip("/")
CACHE_SECONDS = 3600

# Fields asked for. Including places.reviews lets us compare customer review text too.
FIELD_MASK = ",".join([
    "places.id", "places.displayName", "places.formattedAddress", "places.rating",
    "places.userRatingCount", "places.nationalPhoneNumber", "places.websiteUri",
    "places.googleMapsUri", "places.businessStatus", "places.reviews",
])


class Store(BaseModel):
    place_id: str
    name: str
    address: str | None = None
    rating: float | None = None
    rating_count: int = 0
    phone: str | None = None
    website: str | None = None
    maps_url: str | None = None
    image: str | None = None
    score: float = 0  # combined rating + review sentiment score used for ranking
    review_sentiment: float | None = None
    review_summary: str | None = None
    review_pros: list[str] = Field(default_factory=list)
    review_cons: list[str] = Field(default_factory=list)
    reviews: list[dict] = Field(default_factory=list)
    reviews_analyzed: int = 0
    demo: bool = False


class PlacesError(Exception):
    pass


def configured() -> bool:
    return bool(API_KEY or os.getenv("SERPER_API_KEY"))


_cache: dict[str, tuple[float, list[Store]]] = {}
_review_cache: dict[str, tuple[float, list[dict]]] = {}


def _score(rating: float | None, count: int, prior: float = 3.8, weight: int = 25) -> float:
    """Bayesian average: a 5.0 from 3 people ranks below a 4.6 from 2,000 people."""
    return bayesian_score(rating, count, prior=prior, weight=weight)


def _apply_review_analysis(store: Store, raw_reviews: list[dict]) -> None:
    analysis = analyze_reviews(raw_reviews, overall_rating=store.rating, rating_count=store.rating_count)
    store.score = analysis["review_score"]
    store.review_sentiment = analysis["review_sentiment"]
    store.review_summary = analysis["review_summary"]
    store.review_pros = analysis["review_pros"]
    store.review_cons = analysis["review_cons"]
    store.reviews = analysis["reviews"]
    store.reviews_analyzed = analysis["reviews_analyzed"]


async def _fetch_serper_place_reviews(cid: str, serper_key: str) -> list[dict]:
    if not cid:
        return []
    hit = _review_cache.get(cid)
    if hit and hit[0] > time.time():
        return hit[1]
    out: list[dict] = []
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.post(
                "https://google.serper.dev/reviews",
                json={"cid": cid, "gl": "in", "hl": "en"},
                headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
            )
        if r.status_code == 200:
            for rv in r.json().get("reviews", []):
                txt = rv.get("snippet") or rv.get("text") or ""
                if not txt:
                    continue
                user = rv.get("user") or {}
                out.append({
                    "author": user.get("name") or rv.get("author") or "Google Maps user",
                    "rating": rv.get("rating"),
                    "text": txt,
                    "date": rv.get("date") or rv.get("isoDate"),
                    "source": "Google Maps",
                })
    except Exception as e:
        log.debug("Serper reviews lookup failed for cid=%s: %s", cid, e)
    _review_cache[cid] = (time.time() + CACHE_SECONDS, out)
    return out


async def _serper_places(text: str) -> list[Store]:
    serper_key = os.getenv("SERPER_API_KEY", "")
    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.post(
            "https://google.serper.dev/places",
            json={"q": text, "gl": "in", "hl": "en", "num": 20},
            headers={"X-API-KEY": serper_key, "Content-Type": "application/json"},
        )
    if r.status_code != 200:
        raise PlacesError(f"Serper Places error (HTTP {r.status_code})")
    stores: list[tuple[Store, str]] = []
    for p in r.json().get("places", []):
        rating = p.get("rating")
        count = int(p.get("ratingCount") or 0)
        cid = str(p.get("cid") or "")
        maps_url = f"https://www.google.com/maps?cid={cid}" if cid else None
        img = p.get("thumbnailUrl") or p.get("imageUrl")
        st = Store(
            place_id=cid or str(p.get("position") or ""),
            name=p.get("title") or "Unnamed shop",
            address=p.get("address"),
            rating=float(rating) if rating is not None else None,
            rating_count=count,
            phone=p.get("phoneNumber"),
            website=p.get("website"),
            maps_url=maps_url,
            image=img if isinstance(img, str) and img.startswith("https://") else None,
            score=_score(float(rating) if rating is not None else None, count),
        )
        stores.append((st, cid))

    stores.sort(key=lambda pair: pair[0].score, reverse=True)
    # Only fetch & compare reviews for stores tied on rating or Bayesian average rating.
    top_candidates = stores[:8]
    score_counts = Counter(st.score for st, _ in top_candidates if st.score > 0)
    rating_counts = Counter(round(st.rating, 2) for st, _ in top_candidates if st.rating is not None)
    tied = [
        (st, cid) for st, cid in top_candidates
        if (st.score > 0 and score_counts[st.score] > 1)
        or (st.rating is not None and rating_counts[round(st.rating, 2)] > 1)
    ]
    if tied:
        review_lists = await asyncio.gather(
            *(_fetch_serper_place_reviews(cid, serper_key) for _, cid in tied)
        )
        for (st, _), raw_revs in zip(tied, review_lists):
            _apply_review_analysis(st, raw_revs)

    ranked = [st for st, _ in stores]
    ranked.sort(key=lambda s: s.score, reverse=True)
    return ranked


async def top_stores(query: str, city: str | None, n: int = 20) -> list[Store]:
    """The n best-rated & reviewed open shops on Google for `query` in `city` (or in India)."""
    text = f"{query} in {city}" if city else f"{query} in India"
    key = text.lower()
    hit = _cache.get(key)
    if hit and hit[0] > time.time():
        return hit[1][:n]

    if not API_KEY and os.getenv("SERPER_API_KEY"):
        stores = await _serper_places(text)
        _cache[key] = (time.time() + CACHE_SECONDS, stores)
        return stores[:n]

    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.post(
            f"{API_BASE}/v1/places:searchText",
            json={"textQuery": text, "regionCode": "IN", "languageCode": "en", "pageSize": 20},
            headers={"X-Goog-Api-Key": API_KEY, "X-Goog-FieldMask": FIELD_MASK},
        )
    if r.status_code != 200:
        try:
            msg = r.json().get("error", {}).get("message")
        except ValueError:
            msg = None
        raise PlacesError(f"Google Places error (HTTP {r.status_code}){': ' + msg if msg else ''}")
    stores_with_revs: list[tuple[Store, list[dict]]] = []
    for p in r.json().get("places", []):
        if p.get("businessStatus") not in (None, "OPERATIONAL"):
            continue  # skip closed shops
        rating = p.get("rating")
        count = int(p.get("userRatingCount") or 0)
        raw_revs = []
        for rv in p.get("reviews", []) or []:
            txt = (rv.get("text") or {}).get("text") or (rv.get("originalText") or {}).get("text") or ""
            if txt:
                raw_revs.append({
                    "author": (rv.get("authorAttribution") or {}).get("displayName") or "Google Maps user",
                    "rating": rv.get("rating"),
                    "text": txt,
                    "date": rv.get("relativePublishTimeDescription"),
                    "source": "Google Maps",
                })
        st = Store(
            place_id=p.get("id", ""), name=(p.get("displayName") or {}).get("text") or "Unnamed shop",
            address=p.get("formattedAddress"), rating=rating, rating_count=count,
            phone=p.get("nationalPhoneNumber"), website=p.get("websiteUri"),
            maps_url=p.get("googleMapsUri"), score=_score(rating, count),
        )
        stores_with_revs.append((st, raw_revs))
    score_counts = Counter(st.score for st, _ in stores_with_revs if st.score > 0)
    rating_counts = Counter(round(st.rating, 2) for st, _ in stores_with_revs if st.rating is not None)
    for st, raw_revs in stores_with_revs:
        if (st.score > 0 and score_counts[st.score] > 1) or (st.rating is not None and rating_counts[round(st.rating, 2)] > 1):
            _apply_review_analysis(st, raw_revs)
    stores = [st for st, _ in stores_with_revs]
    stores.sort(key=lambda s: s.score, reverse=True)
    _cache[key] = (time.time() + CACHE_SECONDS, stores)
    return stores[:n]


def demo_stores(query: str, city: str | None, n: int = 15) -> list[Store]:
    """FICTIONAL shops so the page can be tried without a Google key."""
    import hashlib
    import random
    rng = random.Random(int(hashlib.sha256(f"{query}|{city}".encode()).hexdigest()[:12], 16))
    names = [
        "Sample Electronics", "Demo Retail Hub", "Example Mart", "Test Traders", "Mock Store",
        "Placeholder Bazaar", "Dummy Showroom", "Metro Appliance Center", "City Square Digital",
        "Central Plaza Store", "Prime Value Mart", "Heritage Gallery", "Apex Retail Outlet",
        "Sunrise Megastore", "Grand Junction Shop",
    ]
    sample_revs = [
        ("Genuine original products and helpful staff. Reasonable price and quick billing.", 5),
        ("Good variety in stock, polite service and smooth warranty explanation.", 4),
        ("Nice showroom, though weekend billing took a bit longer than expected.", 4),
    ]
    out = []
    for name in rng.sample(names, min(n, len(names))):
        rating, count = round(rng.uniform(3.6, 4.9), 1), rng.randint(20, 2500)
        st = Store(place_id="demo", name=f"{name} (DEMO)", address=f"Fictional address, {city or 'India'}",
                   rating=rating, rating_count=count, score=_score(rating, count), demo=True)
        _apply_review_analysis(
            st,
            [{"author": "Demo Reviewer", "rating": r, "text": t, "source": "DEMO"} for t, r in sample_revs],
        )
        out.append(st)
    return sorted(out, key=lambda s: s.score, reverse=True)
