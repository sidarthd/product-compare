"""Where product data, ratings and reviews come from.

| Source      | How                         | Gives                                              |
|-------------|-----------------------------|----------------------------------------------------|
| This site   | buyers' own reviews         | ratings + review text                              |
| Google      | Places / Serper API         | top-rated shops: rating, address, phone, website   |
| Web Search  | Serper / SerpApi / Gemini   | top 5 online vendors (price-wise & ratings-wise)   |
| Demo        | sample product catalog      | specs & baseline ratings for side-by-side compare  |
"""
from __future__ import annotations

import logging
from urllib.parse import quote_plus

from .. import reviews_store, vendor_prices
from ..models import Link, Product, SourceRating, SourceStatus
from . import demo, google_places

log = logging.getLogger(__name__)


def status() -> list[SourceStatus]:
    search_provider = vendor_prices.configured_provider()
    return [
        SourceStatus(id="google", name="Google (shops)", status="connected" if google_places.configured() else "not_configured",
                     provides="Top-rated shops with Google rating, address, phone, website",
                     detail=None if google_places.configured() else "Set GOOGLE_MAPS_API_KEY or SERPER_API_KEY"),
        SourceStatus(id="web_search", name="Google/Web Search",
                     status="connected" if search_provider else "not_configured",
                     provides="Top 5 online vendors (price-wise & ratings-wise)",
                     detail=f"Using {search_provider}" if search_provider else
                            "Set SERPER_API_KEY, SERPAPI_API_KEY, or GEMINI_API_KEY"),
        SourceStatus(id="user", name="This site", status="connected",
                     provides="Ratings and reviews written by your buyers"),
    ]


def _links(p: Product) -> list[Link]:
    q = quote_plus(p.title if p.source != "demo" else p.subcategory)
    return [Link(label="Search on Google", url=f"https://www.google.com/search?q={q}")]


async def find_products(category: str, subcategory: str) -> tuple[list[Product], str, str | None]:
    """Products for a sub-category. Returns (products, data source, note)."""
    return [_with_links(p) for p in demo.products(category, subcategory)], "demo", None


def _with_links(p: Product) -> Product:
    p.links = _links(p)
    return p


async def enrich(products: list[Product]) -> list[Product]:
    """Add buyers' own reviews to products being compared."""
    own = reviews_store.reviews_for([p.id for p in products])
    out = []
    for p in products:
        p = p.model_copy(deep=True)
        p.ratings = [r for r in p.ratings if r.source != "user"]
        p.reviews = [r for r in p.reviews if r.source != "user"]
        mine = own.get(p.id, [])
        if mine:
            p.ratings.append(SourceRating(
                source="user", label="Buyers on this site", count=len(mine),
                rating=round(sum(r.rating for r in mine) / len(mine), 1)))
        p.reviews = mine + p.reviews
        out.append(p)
    return out
