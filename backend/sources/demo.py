"""FICTIONAL sample products, used when no real data source is configured.

Everything here is made up: brands, models, prices, ratings and reviews.
The UI marks it "DEMO". Brands are invented so that no real company is given
fake ratings. Output is deterministic (seeded from the sub-category name).
"""
from __future__ import annotations

import hashlib
import random
from datetime import date, timedelta

from ..catalogue import CATEGORIES
from ..models import Link, Product, Review, SourceRating

_BRANDS = ["Nexora", "Veltrix", "Auralis", "Trivana", "Zenmark", "Orbix", "Lumio",
           "Kavira", "Solvex", "Pravon", "Elmora", "Qubra"]

# Review texts by quality tier, so the AI comparison has real signal.
_REVIEWS = {
    "good": [
        ("Excellent build quality", "Feels premium and has worked perfectly for three months. Worth every rupee."),
        ("Better than expected", "Does exactly what the description says. Setup took five minutes."),
        ("Great value", "Compared four options at this price and this one has the best features."),
        ("Reliable", "Daily use for months, no issues at all. Warranty registration was easy."),
        ("Highly recommend", "Good quality materials and the finish is neat. Would buy again."),
    ],
    "mixed": [
        ("Good but not perfect", "Works well, but the build feels a bit cheap compared to the photos."),
        ("Average", "Does the job. Instructions were unclear and a part was hard to fit."),
        ("Okay for the price", "Performance is fine; it started making a small noise after a month."),
        ("Mixed feelings", "Main features are good but one of the advertised features does not work well."),
        ("Decent", "Fine for light use. Service centre took two weeks to respond to a query."),
    ],
    "bad": [
        ("Stopped working", "Stopped working within three weeks and the warranty claim was rejected."),
        ("Not as described", "Quality is nothing like the listing. Looks and feels very cheap."),
        ("Poor quality", "Broke on the second use. Customer care did not respond to emails."),
        ("Avoid", "Received a used-looking unit with scratches. Replacement was also faulty."),
        ("Disappointed", "Specs are exaggerated; real-world performance is far below what is claimed."),
    ],
}
_REVIEWERS = ["A. Sharma", "R. Iyer", "M. Khan", "S. Reddy", "P. Patel", "K. Nair",
              "D. Singh", "V. Rao", "N. Gupta", "T. Joseph", "L. Das", "B. Mehta"]


def _rng(*parts: str) -> random.Random:
    return random.Random(int(hashlib.sha256("|".join(parts).encode()).hexdigest()[:12], 16))


def demo_id(subcategory: str, i: int) -> str:
    return "demo-" + hashlib.sha256(f"{subcategory}|{i}".encode()).hexdigest()[:10]


def products(category: str, subcategory: str, n: int = 6) -> list[Product]:
    cat = CATEGORIES[category]
    base = cat["products"].get(subcategory) or next(iter(cat["products"].values()))
    rng = _rng(category, subcategory)
    brands = rng.sample(_BRANDS, n)
    tiers = ["good", "good", "mixed", "mixed", "bad", rng.choice(["good", "mixed"])]
    rng.shuffle(tiers)
    out = []
    for i, (brand, tier) in enumerate(zip(brands, tiers)):
        r = _rng(subcategory, str(i))
        specs = {k: r.choice(v) for k, v in cat["specs"].items() if k != "Brand"}
        specs = {"Brand": brand, **specs}
        model = f"{r.choice('AXSPZ')}{r.randint(1, 9)}{r.choice(['', ' Pro', ' Plus', ' Lite'])}"
        price = round(base * r.uniform(0.8, 1.25), -1)
        star = {"good": (4.2, 4.7), "mixed": (3.4, 4.0), "bad": (2.3, 3.1)}[tier]
        revs = []
        for j, (title, text) in enumerate(r.sample(_REVIEWS[tier], 3) + r.sample(_REVIEWS["mixed" if tier != "mixed" else "good"], 1)):
            good = (title, text) in _REVIEWS["good"]
            bad = (title, text) in _REVIEWS["bad"]
            revs.append(Review(
                author=r.choice(_REVIEWERS), title=title, text=text, source="demo",
                rating=r.choice([4, 5]) if good else r.choice([1, 2]) if bad else r.choice([3, 4]),
                date=(date(2026, 11, 30) - timedelta(days=r.randint(5, 330))).isoformat(),
            ))
        pid = demo_id(subcategory, i)
        out.append(Product(
            id=pid, category=category, subcategory=subcategory, source="demo",
            title=f"{brand} {model} {subcategory}", brand=brand, price=price, specs=specs,
            features=[f"{k}: {v}" for k, v in list(specs.items())[1:4]],
            ratings=[
                SourceRating(source="demo-marketplace", label="Marketplace (demo)",
                             rating=round(r.uniform(*star), 1), count=r.randint(40, 4200)),
                SourceRating(source="demo-brand", label="Brand reviews site (demo)", scope="brand",
                             rating=round(r.uniform(*star) - 0.3, 1), count=r.randint(15, 900)),
            ],
            reviews=revs,
            links=[],
        ))
    return out
