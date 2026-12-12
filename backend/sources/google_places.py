"""Shops that sell a product, with their Google ratings, from Google's official Places API.

Uses Text Search (New): POST https://places.googleapis.com/v1/places:searchText
It finds businesses (shops, dealers, showrooms) on Google Maps and returns their
Google rating, number of ratings, address, phone, website and Maps link.
It does NOT return product prices - Google has no public API for shop prices
(Google Shopping data is only available to merchants for their own products).

Settings (environment variables):
  GOOGLE_MAPS_API_KEY     key from Google Cloud Console with "Places API (New)" enabled
  GOOGLE_PLACES_API_BASE  default https://places.googleapis.com

Google's terms: show the results with Google attribution and a link to Google Maps
(the page does both), and don't store Places content long term. Results are kept
in memory for at most 1 hour, never written to disk.
"""
from __future__ import annotations

import logging
import os
import time

import httpx
from pydantic import BaseModel

log = logging.getLogger(__name__)

API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")
API_BASE = os.getenv("GOOGLE_PLACES_API_BASE", "https://places.googleapis.com").rstrip("/")
CACHE_SECONDS = 3600

# Fields asked for. Phone and website are billed at a higher Places SKU than name/rating.
FIELD_MASK = ",".join([
    "places.id", "places.displayName", "places.formattedAddress", "places.rating",
    "places.userRatingCount", "places.nationalPhoneNumber", "places.websiteUri",
    "places.googleMapsUri", "places.businessStatus",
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
    score: float = 0  # rating adjusted for number of ratings, used for ranking
    demo: bool = False


class PlacesError(Exception):
    pass


def configured() -> bool:
    return bool(API_KEY or os.getenv("SERPER_API_KEY"))


_cache: dict[str, tuple[float, list[Store]]] = {}


def _score(rating: float | None, count: int, prior: float = 3.8, weight: int = 25) -> float:
    """Bayesian average: a 5.0 from 3 people ranks below a 4.6 from 2,000 people."""
    if rating is None:
        return 0.0
    return round((prior * weight + rating * count) / (weight + count), 3)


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
    stores = []
    for p in r.json().get("places", []):
        rating = p.get("rating")
        count = int(p.get("ratingCount") or 0)
        cid = p.get("cid")
        maps_url = f"https://www.google.com/maps?cid={cid}" if cid else None
        img = p.get("thumbnailUrl") or p.get("imageUrl")
        stores.append(Store(
            place_id=str(cid or p.get("position") or ""),
            name=p.get("title") or "Unnamed shop",
            address=p.get("address"),
            rating=float(rating) if rating is not None else None,
            rating_count=count,
            phone=p.get("phoneNumber"),
            website=p.get("website"),
            maps_url=maps_url,
            image=img if isinstance(img, str) and img.startswith("https://") else None,
            score=_score(float(rating) if rating is not None else None, count),
        ))
    stores.sort(key=lambda s: s.score, reverse=True)
    return stores


async def top_stores(query: str, city: str | None, n: int = 5) -> list[Store]:
    """The n best-rated open shops on Google for `query` in `city` (or in India)."""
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
    stores = []
    for p in r.json().get("places", []):
        if p.get("businessStatus") not in (None, "OPERATIONAL"):
            continue  # skip closed shops
        rating = p.get("rating")
        count = int(p.get("userRatingCount") or 0)
        stores.append(Store(
            place_id=p.get("id", ""), name=(p.get("displayName") or {}).get("text") or "Unnamed shop",
            address=p.get("formattedAddress"), rating=rating, rating_count=count,
            phone=p.get("nationalPhoneNumber"), website=p.get("websiteUri"),
            maps_url=p.get("googleMapsUri"), score=_score(rating, count),
        ))
    stores.sort(key=lambda s: s.score, reverse=True)
    _cache[key] = (time.time() + CACHE_SECONDS, stores)
    return stores[:n]


def demo_stores(query: str, city: str | None, n: int = 5) -> list[Store]:
    """FICTIONAL shops so the page can be tried without a Google key."""
    import hashlib
    import random
    rng = random.Random(int(hashlib.sha256(f"{query}|{city}".encode()).hexdigest()[:12], 16))
    names = ["Sample Electronics", "Demo Retail Hub", "Example Mart", "Test Traders", "Mock Store",
             "Placeholder Bazaar", "Dummy Showroom"]
    out = []
    for name in rng.sample(names, n):
        rating, count = round(rng.uniform(3.6, 4.8), 1), rng.randint(20, 2500)
        out.append(Store(place_id="demo", name=f"{name} (DEMO)", address=f"Fictional address, {city or 'India'}",
                         rating=rating, rating_count=count, score=_score(rating, count), demo=True))
    return sorted(out, key=lambda s: s.score, reverse=True)
