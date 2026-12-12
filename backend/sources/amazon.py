"""Amazon.in products through Amazon's official Creators API.

The Creators API replaced the Product Advertising API (PA-API 5.0) in 2026. It needs an
Amazon Associates account that is approved for API access; create the credentials in
Associates Central (amazon.in) -> Tools -> Creators API.

What it provides here: title, brand, features, technical details, price, image,
product page link and the customer star rating and rating count.
What it does NOT provide: the text of customer reviews. The app links to the
product page so buyers can read them on Amazon.

Settings (environment variables):
  AMAZON_CREDENTIAL_ID      Credential ID     (v3.x starts with amzn1.application-oa2-client)
  AMAZON_CREDENTIAL_SECRET  Credential secret (v3.x starts with amzn1.oa2-cs.v1)
  AMAZON_PARTNER_TAG        Your Associates tracking ID, e.g. yourtag-21
  AMAZON_TOKEN_URL          default https://api.amazon.co.uk/auth/o2/token (credential v3.x for EU, Middle East and India)
  AMAZON_API_BASE           default https://creatorsapi.amazon
  AMAZON_MARKETPLACE        default www.amazon.in

NOTE: written from Amazon's published overview of the Creators API, without a live
account to test against. The request and response field names below are in one
place (RESOURCES, _search_body, _parse_item) so they are easy to adjust if Amazon's
reference differs; the parser accepts camelCase and PascalCase keys.
Amazon's licence requires prices to be refreshed regularly: results are cached for 1 hour.
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
import time

import httpx

from ..models import Product, SourceRating

log = logging.getLogger(__name__)

CREDENTIAL_ID = os.getenv("AMAZON_CREDENTIAL_ID", "")
CREDENTIAL_SECRET = os.getenv("AMAZON_CREDENTIAL_SECRET", "")
PARTNER_TAG = os.getenv("AMAZON_PARTNER_TAG", "")
TOKEN_URL = os.getenv("AMAZON_TOKEN_URL", "https://api.amazon.co.uk/auth/o2/token")
API_BASE = os.getenv("AMAZON_API_BASE", "https://creatorsapi.amazon").rstrip("/")
MARKETPLACE = os.getenv("AMAZON_MARKETPLACE", "www.amazon.in")
CACHE_SECONDS = 3600

RESOURCES = [
    "itemInfo.title", "itemInfo.byLineInfo", "itemInfo.features", "itemInfo.technicalInfo",
    "itemInfo.productInfo", "offersV2.listings.price", "images.primary.medium",
    "customerReviews.count", "customerReviews.starRating",
]


class AmazonError(Exception):
    pass


def configured() -> bool:
    return bool(CREDENTIAL_ID and CREDENTIAL_SECRET and PARTNER_TAG)


_token: tuple[str, float] | None = None  # (access token, expiry time)
_cache: dict[str, tuple[float, list[Product]]] = {}


async def _access_token(client: httpx.AsyncClient) -> str:
    global _token
    if _token and _token[1] > time.time() + 60:
        return _token[0]
    r = await client.post(TOKEN_URL, data={
        "grant_type": "client_credentials", "client_id": CREDENTIAL_ID,
        "client_secret": CREDENTIAL_SECRET, "scope": "creatorsapi::default",
    })
    if r.status_code != 200:
        raise AmazonError(f"token request failed (HTTP {r.status_code}); check AMAZON_CREDENTIAL_ID/SECRET")
    body = r.json()
    _token = (body["access_token"], time.time() + float(body.get("expires_in", 3600)))
    return _token[0]


def _search_body(keywords: str, count: int) -> dict:
    return {
        "keywords": keywords, "searchIndex": "All", "itemCount": count,
        "partnerTag": PARTNER_TAG, "marketplace": MARKETPLACE, "resources": RESOURCES,
    }


def _get(d, *path):
    """Follow keys case-insensitively (handles camelCase and PascalCase responses)."""
    for key in path:
        if isinstance(d, list):
            d = d[key] if isinstance(key, int) and len(d) > key else None
        elif isinstance(d, dict):
            d = next((v for k, v in d.items() if k.lower() == str(key).lower()), None)
        else:
            return None
        if d is None:
            return None
    return d


def _price(item) -> float | None:
    for path in (("offersV2", "listings", 0, "price", "money", "amount"),
                 ("offersV2", "listings", 0, "price", "amount"),
                 ("offers", "listings", 0, "price", "amount")):
        v = _get(item, *path)
        if isinstance(v, (int, float)):
            return float(v)
    return None


def _specs(item) -> dict[str, str]:
    specs: dict[str, str] = {}
    brand = _get(item, "itemInfo", "byLineInfo", "brand", "displayValue")
    if brand:
        specs["Brand"] = str(brand)
    for group in ("technicalInfo", "productInfo"):
        for key, val in (_get(item, "itemInfo", group) or {}).items():
            dv = _get(val, "displayValue") if isinstance(val, dict) else None
            name = re.sub(r"(?<!^)(?=[A-Z])", " ", key[0].upper() + key[1:])
            if isinstance(dv, (str, int, float)):
                specs.setdefault(name, str(dv))
            elif isinstance(dv, dict) and _get(dv, "value") is not None:  # e.g. a size with its unit
                specs.setdefault(name, f"{_get(dv, 'value')} {_get(dv, 'unit') or ''}".strip())
    return specs


def _parse_item(item: dict, category: str, subcategory: str) -> Product | None:
    asin = _get(item, "asin")
    title = _get(item, "itemInfo", "title", "displayValue")
    if not asin or not title:
        return None
    url = _get(item, "detailPageURL")
    star = _get(item, "customerReviews", "starRating", "value")
    count = _get(item, "customerReviews", "count")
    features = [str(f) for f in (_get(item, "itemInfo", "features", "displayValues") or [])][:8]
    return Product(
        id=f"amz-{asin}", category=category, subcategory=subcategory, source="amazon",
        title=str(title), brand=_get(item, "itemInfo", "byLineInfo", "brand", "displayValue"),
        price=_price(item), image=_get(item, "images", "primary", "medium", "url"),
        specs=_specs(item), features=features, url=url,
        ratings=[SourceRating(
            source="amazon", label="Amazon.in", url=url,
            rating=float(star) if isinstance(star, (int, float)) else None,
            count=int(count) if isinstance(count, (int, float)) else None,
            note=None if star is not None else "rating not returned by the API",
        )],
    )


async def search(category: str, subcategory: str, count: int = 10) -> list[Product]:
    key = hashlib.sha1(f"{category}|{subcategory}".encode()).hexdigest()
    hit = _cache.get(key)
    if hit and hit[0] > time.time():
        return hit[1]
    async with httpx.AsyncClient(timeout=20) as client:
        token = await _access_token(client)
        r = await client.post(
            f"{API_BASE}/catalog/v1/searchItems",
            json=_search_body(subcategory, count),
            headers={"Authorization": f"Bearer {token}", "x-marketplace": MARKETPLACE,
                     "Content-Type": "application/json"},
        )
    if r.status_code == 429:
        raise AmazonError("Amazon rate limit reached; try again in a minute")
    if r.status_code != 200:
        msg = _get(r.json(), "errors", 0, "message") if "json" in r.headers.get("content-type", "") else None
        raise AmazonError(f"searchItems failed (HTTP {r.status_code}){': ' + str(msg) if msg else ''}")
    items = _get(r.json(), "searchResult", "items") or []
    found = [p for p in (_parse_item(i, category, subcategory) for i in items) if p]
    _cache[key] = (time.time() + CACHE_SECONDS, found)
    return found
