"""Brand reputation from Trustpilot's official API.

Trustpilot reviews are mostly about a COMPANY (service, delivery, support), not about
one product, so the app shows them as "brand" ratings and reviews.

You need a Trustpilot API key (apply through Trustpilot's developer portal,
developers.trustpilot.com). Do not scrape trustpilot.com: its terms forbid it.

Settings (environment variables):
  TRUSTPILOT_API_KEY      your API key (sent in the `apikey` header)
  TRUSTPILOT_API_BASE     default https://api.trustpilot.com
  BRAND_DOMAINS_FILE      optional JSON file {"Brand name": "brand-domain.com"}; default data/brand_domains.json

Trustpilot finds a business by its website domain. For brands not listed in the
brand-domains file, "<brand>.com" is tried.

Endpoints used (public Business Units API):
  GET /v1/business-units/find?name=<domain>
  GET /v1/business-units/<id>/reviews?perPage=<n>&orderBy=createdat.desc
"""
from __future__ import annotations

import json
import logging
import os
import re
import time
from pathlib import Path

import httpx
from urllib.parse import quote_plus

from ..models import Review, SourceRating

log = logging.getLogger(__name__)

API_KEY = os.getenv("TRUSTPILOT_API_KEY", "")
API_BASE = os.getenv("TRUSTPILOT_API_BASE", "https://api.trustpilot.com").rstrip("/")
DOMAINS_FILE = Path(os.getenv("BRAND_DOMAINS_FILE",
                              Path(__file__).resolve().parents[2] / "data" / "brand_domains.json"))
CACHE_SECONDS = 6 * 3600
_cache: dict[str, tuple[float, tuple[SourceRating, list[Review]]]] = {}


def configured() -> bool:
    return bool(API_KEY)


def _domain(brand: str) -> str:
    try:
        mapping = json.loads(DOMAINS_FILE.read_text())
        for name, dom in mapping.items():
            if name.lower() == brand.lower():
                return dom
    except (OSError, ValueError):
        pass
    return re.sub(r"[^a-z0-9]", "", brand.lower()) + ".com"


def search_url(brand: str) -> str:
    return "https://www.trustpilot.com/search?query=" + quote_plus(brand)


async def brand_reputation(brand: str, n_reviews: int = 10) -> tuple[SourceRating, list[Review]]:
    """TrustScore and latest reviews for a brand. Never raises: problems go in `note`."""
    key = brand.lower()
    hit = _cache.get(key)
    if hit and hit[0] > time.time():
        return hit[1]
    domain = _domain(brand)
    rating = SourceRating(source="trustpilot", label="Trustpilot", scope="brand", url=search_url(brand))
    reviews: list[Review] = []
    try:
        async with httpx.AsyncClient(timeout=15, headers={"apikey": API_KEY}) as client:
            r = await client.get(f"{API_BASE}/v1/business-units/find", params={"name": domain})
            if r.status_code == 404:
                rating.note = f"{brand} ({domain}) not found on Trustpilot"
            elif r.status_code != 200:
                rating.note = f"Trustpilot error (HTTP {r.status_code})"
            else:
                bu = r.json()
                score = bu.get("score") or {}
                rating.rating = score.get("trustScore") or score.get("stars")
                total = (bu.get("numberOfReviews") or {}).get("total")
                rating.count = int(total) if total is not None else None
                rating.url = f"https://www.trustpilot.com/review/{domain}"
                rating.note = f"reviews of {bu.get('displayName') or brand} as a company"
                rr = await client.get(f"{API_BASE}/v1/business-units/{bu['id']}/reviews",
                                      params={"perPage": n_reviews, "orderBy": "createdat.desc"})
                if rr.status_code == 200:
                    for x in rr.json().get("reviews", []):
                        if not x.get("text"):
                            continue
                        reviews.append(Review(
                            author=(x.get("consumer") or {}).get("displayName") or "Trustpilot user",
                            rating=x.get("stars"), title=x.get("title"), text=x["text"][:1500],
                            date=(x.get("createdAt") or "")[:10] or None,
                            source="trustpilot", scope="brand", url=rating.url,
                        ))
    except httpx.HTTPError as e:
        log.warning("Trustpilot request failed: %s", e)
        rating.note = "could not reach Trustpilot"
    _cache[key] = (time.time() + CACHE_SECONDS, (rating, reviews))
    return rating, reviews
