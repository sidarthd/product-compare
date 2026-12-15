"""FastAPI app: pick a category and sub-category, import products, ratings and reviews,
and compare them.

Run:  uvicorn backend.app:app --reload --port 8002   (from the project root)
"""
from __future__ import annotations

import asyncio
import logging
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from . import review_ai, reviews_store, sources, vendor_prices
from .catalogue import CATEGORIES, DEPARTMENT_OF
from .models import Category, CompareRequest, NewReview, Product
from .sources import google_places
from .subcategory_specs import rules_for, specs_for

logging.basicConfig(level=logging.INFO)
APP_VERSION = "2.2 (top 5 stores & online vendors)"
app = FastAPI(title="Product Compare", version=APP_VERSION)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok", "version": APP_VERSION}


@app.middleware("http")
async def no_cache_frontend(request, call_next):
    """Make browsers re-check the page and its scripts, so code updates show up at once."""
    response = await call_next(request)
    if request.url.path == "/" or request.url.path.startswith("/static/"):
        response.headers["Cache-Control"] = "no-cache"
    return response


def _slug(s: str) -> str:
    return "".join(c.lower() if c.isalnum() else "-" for c in s).strip("-")


_CATS = [Category(id=_slug(name), name=name, group=DEPARTMENT_OF.get(name, "Other"),
                  subcategories=list(c["products"])) for name, c in CATEGORIES.items()]

CITIES = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune",
          "Ahmedabad", "Jaipur", "Lucknow", "Kochi", "Chandigarh", "Indore", "Coimbatore"]

# products seen in this process, so compare/review calls can look them up by id
_products: dict[str, Product] = {}


def _get_many(ids: list[str]) -> list[Product]:
    missing = [i for i in ids if i not in _products]
    if missing:
        raise HTTPException(404, f"Unknown product ids (load the sub-category again first): {missing}")
    return [_products[i] for i in ids]


@app.get("/api/version")
def version():
    return {"version": APP_VERSION}


@app.get("/api/categories")
def categories():
    return {"categories": [c.model_dump() for c in _CATS]}


@app.get("/api/sources")
def source_status():
    return {"sources": [s.model_dump() for s in sources.status()]}


def _category(category: str, subcategory: str) -> Category:
    cat = next((c for c in _CATS if category in (c.id, c.name)), None)
    if cat is None or subcategory not in cat.subcategories:
        raise HTTPException(404, "Unknown category or sub-category")
    return cat


@app.get("/api/cities")
def cities():
    return {"cities": CITIES}


@app.get("/api/specs")
def subcategory_specs(category: str = Query(...), subcategory: str = Query(...)):
    """Return tailored specification options and cascading rules for the chosen sub-category."""
    cat = _category(category, subcategory)
    fallback = CATEGORIES[cat.name].get("specs") if cat.name in CATEGORIES else None
    specs = specs_for(cat.name, subcategory, fallback)
    return {
        "category": cat.name,
        "subcategory": subcategory,
        "specs": specs,
        "rules": rules_for(cat.name, subcategory, specs),
    }


@app.get("/api/vendors/stores")
async def vendor_stores(category: str = Query(...), subcategory: str = Query(...),
                        city: str | None = Query(None), specs: str | None = Query(None),
                        n: int = Query(20, ge=1, le=50)):
    """Top physical shops by Google rating & reviews (Google Places API). Fictional DEMO shops without a key."""
    cat = _category(category, subcategory)
    query = f"{cat.name} store"
    if not google_places.configured():
        return {"status": "demo", "query": query, "city": city,
                "note": "Google is not connected (set GOOGLE_MAPS_API_KEY or SERPER_API_KEY), so these shops are fictional DEMO data.",
                "stores": [s.model_dump() for s in google_places.demo_stores(query, city, n=min(n, 15))]}
    try:
        stores = await google_places.top_stores(query, city, n=n)
    except (google_places.PlacesError, Exception) as e:  # never break the page on a source failure
        logging.getLogger(__name__).warning("Places search failed: %s", e)
        return {"status": "error", "query": query, "city": city, "note": str(e), "stores": []}
    return {"status": "ok", "query": query, "city": city,
            "stores": [s.model_dump() for s in stores]}


@app.get("/api/vendors/prices")
async def vendor_prices_(category: str = Query(...), subcategory: str = Query(...),
                         city: str | None = Query(None), specs: str | None = Query(None),
                         n: int = Query(50, ge=1, le=60)):
    """Online vendors (both price-wise and ratings/reviews-wise) via Google/web search."""
    cat = _category(category, subcategory)
    clean_specs = " ".join((specs or "").split())
    product_query = f"{subcategory} {clean_specs}".strip() if clean_specs else subcategory
    return await vendor_prices.find_prices(product_query, cat.name, city, n=n)


@app.get("/api/vendors/top")
async def vendor_top(category: str = Query(...), subcategory: str = Query(...),
                     city: str | None = Query(None), specs: str | None = Query(None)):
    """Unified endpoint returning combined online + offline vendors (up to 50),
    ranked both price-wise and rating & review-wise."""
    clean_specs = " ".join((specs or "").split())
    product_query = f"{subcategory} {clean_specs}".strip() if clean_specs else subcategory
    stores_res, prices_res = await asyncio.gather(
        vendor_stores(category=category, subcategory=subcategory, city=city, specs=clean_specs or None, n=20),
        vendor_prices_(category=category, subcategory=subcategory, city=city, specs=clean_specs or None, n=50),
    )
    stores = stores_res.get("stores", [])
    by_price = prices_res.get("top_by_price", prices_res.get("offers", []))
    by_rating = prices_res.get("top_by_rating", [])

    # Merge unique online offers + offline stores into a unified pool
    used_imgs: set[str] = set()
    unified: list[dict] = []
    seen_online: set[tuple] = set()
    for o in list(by_price) + list(by_rating):
        key = (o.get("seller"), o.get("product"), o.get("price_inr"), o.get("url"))
        if key in seen_online:
            continue
        seen_online.add(key)
        item = dict(o)
        item["vendor_type"] = "online"
        img = item.get("image")
        if isinstance(img, str) and img.startswith("https://") and img not in used_imgs:
            used_imgs.add(img)
        else:
            item["image"] = None
        unified.append(item)

    store_prices = await vendor_prices.lookup_store_prices(stores, product_query, by_price + by_rating)
    need_img: list[dict] = [it for it in unified if not it.get("image")]
    for idx_s, s in enumerate(stores):
        item = {
            "vendor_type": "offline",
            "seller": s.get("name") or "Physical Store",
            "product": f"{subcategory} (Physical Store)",
            "price_inr": store_prices.get(idx_s),
            "url": s.get("maps_url") or s.get("website") or "",
            "maps_url": s.get("maps_url"),
            "website": s.get("website"),
            "address": s.get("address"),
            "phone": s.get("phone"),
            "rating": s.get("rating"),
            "rating_count": s.get("rating_count", 0),
            "score": s.get("score", 0.0),
            "review_sentiment": s.get("review_sentiment"),
            "review_summary": s.get("review_summary"),
            "review_pros": s.get("review_pros", []),
            "review_cons": s.get("review_cons", []),
            "reviews": s.get("reviews", []),
            "reviews_analyzed": s.get("reviews_analyzed", 0),
            "image": None,
            "note": None,
            "demo": s.get("demo", False),
        }
        img = s.get("image")
        if isinstance(img, str) and img.startswith("https://") and img not in used_imgs:
            used_imgs.add(img)
            item["image"] = img
            s["image"] = img
        else:
            s["image"] = None
            need_img.append(item)
        unified.append(item)

    if need_img:
        pool = await vendor_prices.google_image_urls(product_query, limit=40, category=category)
        if len([u for u in pool if u not in used_imgs]) < len(need_img):
            extra = await vendor_prices.google_image_urls(f"{subcategory} India", limit=40, category=category)
            pool = pool + [u for u in extra if u not in pool]
        for item in need_img:
            picked = next((u for u in pool if u not in used_imgs), None)
            if picked:
                used_imgs.add(picked)
                item["image"] = picked

    items_by_price = sorted(
        unified,
        key=lambda it: (
            0 if it.get("price_inr") is not None else 1,
            it.get("price_inr") if it.get("price_inr") is not None else 1e12,
            -(it.get("score") or 0.0),
        ),
    )[:50]

    items_by_rating = sorted(
        unified,
        key=lambda it: (
            it.get("score") or 0.0,
            it.get("rating") or 0.0,
            it.get("rating_count") or 0,
            -(it.get("price_inr") if it.get("price_inr") is not None else 1e12),
        ),
        reverse=True,
    )[:50]

    return {
        "category": category,
        "subcategory": subcategory,
        "specs": clean_specs or None,
        "product_query": product_query,
        "city": city,
        "stores_status": stores_res.get("status"),
        "stores_note": stores_res.get("note"),
        "stores": stores[:5],
        "online_status": prices_res.get("status"),
        "online_provider": prices_res.get("provider"),
        "online_note": prices_res.get("note"),
        "online_searched": prices_res.get("searched", 0),
        "online_dropped": prices_res.get("dropped", 0),
        "online_by_price": by_price[:5],
        "online_by_rating": by_rating[:5],
        "items_by_price": items_by_price,
        "items_by_rating": items_by_rating,
        "total_count": len(items_by_rating),
    }


@app.get("/api/products")
async def products(category: str = Query(...), subcategory: str = Query(...)):
    cat = next((c for c in _CATS if category in (c.id, c.name)), None)
    if cat is None or subcategory not in cat.subcategories:
        raise HTTPException(404, "Unknown category or sub-category")
    found, source, note = await sources.find_products(cat.name, subcategory)
    found = await sources.enrich(found)  # adds buyer reviews (and Trustpilot, if configured)
    for p in found:
        _products[p.id] = p
    return {"category": cat.name, "subcategory": subcategory, "source": source, "note": note,
            "sources": [s.model_dump() for s in sources.status()],
            "products": [p.model_dump() for p in found]}


@app.post("/api/compare")
async def compare(req: CompareRequest):
    """Side-by-side table of price, specs and every source's rating."""
    items = await sources.enrich(_get_many(req.product_ids))
    for p in items:
        _products[p.id] = p
    keys: list[str] = []
    for p in items:
        keys += [k for k in p.specs if k not in keys]
    prices = [p.price for p in items if p.price is not None]
    spec_rows = [{"spec": "Price (₹)", "values": {p.id: p.price for p in items},
                  "best": min(prices) if prices else None}]
    for k in keys:
        vals = {p.id: p.specs.get(k) for p in items}
        spec_rows.append({"spec": k, "values": vals, "differs": len(set(vals.values())) > 1})
    labels: dict[str, tuple[str, str]] = {}
    for p in items:
        for r in p.ratings:
            labels.setdefault(r.source, (r.label, r.scope))
    rating_rows = []
    for src, (label, scope) in labels.items():
        vals = {p.id: next((r.model_dump() for r in p.ratings if r.source == src), None) for p in items}
        best = max((v["rating"] for v in vals.values() if v and v["rating"] is not None), default=None)
        rating_rows.append({"source": src, "label": label, "scope": scope, "values": vals, "best": best})
    return {
        "products": [{"id": p.id, "title": p.title, "brand": p.brand, "source": p.source,
                      "url": p.url, "image": p.image, "links": [l.model_dump() for l in p.links]}
                     for p in items],
        "spec_rows": spec_rows, "rating_rows": rating_rows,
        "cheapest_id": min((p for p in items if p.price is not None), key=lambda p: p.price).id if prices else None,
    }


@app.post("/api/compare/ai")
async def compare_ai(req: CompareRequest):
    """Gemini compares the products' specs, prices, ratings and reviews and picks the best."""
    items = await sources.enrich(_get_many(req.product_ids))
    result = await review_ai.compare(items)
    # Exactly what was analysed, so the page can show the evidence behind the verdict.
    result["compared"] = [
        {"product_id": p.id, "title": p.title, "ratings": [r.model_dump() for r in p.ratings],
         "reviews": [r.model_dump() for r in p.reviews], "links": [l.model_dump() for l in p.links]}
        for p in items
    ]
    return result


@app.get("/api/products/{product_id}/reviews")
async def get_reviews(product_id: str):
    p = (await sources.enrich(_get_many([product_id])))[0]
    _products[p.id] = p
    return {"product_id": p.id, "title": p.title, "ratings": [r.model_dump() for r in p.ratings],
            "reviews": [r.model_dump() for r in p.reviews]}


@app.post("/api/products/{product_id}/reviews", status_code=201)
def add_review(product_id: str, body: NewReview):
    """A buyer rates and reviews a product. Stored, and used in later comparisons."""
    p = _get_many([product_id])[0]
    text = " ".join(body.text.split())
    if len(text) < 10:
        raise HTTPException(422, "Please write at least 10 characters.")
    review = reviews_store.add_review(
        product_id=p.id, title=p.title,
        author=" ".join(body.author.split()) or "Anonymous buyer", rating=body.rating, text=text)
    return {"review": review.model_dump()}


FRONTEND = Path(__file__).resolve().parent.parent / "frontend"
app.mount("/static", StaticFiles(directory=FRONTEND), name="static")


@app.get("/")
def index():
    return FileResponse(FRONTEND / "index.html")
