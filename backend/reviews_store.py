"""Storage for ratings and reviews written by the app's own users.

Kept in a small SQLite file (default data/user_reviews.db; override with REVIEWS_DB),
so reviews survive restarts. Each review belongs to one product id
("amz-<ASIN>" for Amazon products, "demo-..." for demo products).
"""
from __future__ import annotations

import os
import sqlite3
from datetime import date
from pathlib import Path

from .models import Review

DB_PATH = Path(os.getenv("REVIEWS_DB", Path(__file__).resolve().parent.parent / "data" / "user_reviews.db"))

_SCHEMA = """
CREATE TABLE IF NOT EXISTS product_reviews (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id  TEXT    NOT NULL,
    title       TEXT    NOT NULL,
    author      TEXT    NOT NULL,
    rating      INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
    text        TEXT    NOT NULL,
    created_on  TEXT    NOT NULL
);
CREATE INDEX IF NOT EXISTS product_reviews_by_product ON product_reviews (product_id);
"""


def _connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(_SCHEMA)
    return conn


def add_review(*, product_id: str, title: str, author: str, rating: int, text: str) -> Review:
    today = date.today().isoformat()
    with _connect() as conn:
        conn.execute(
            "INSERT INTO product_reviews (product_id, title, author, rating, text, created_on)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (product_id, title, author, rating, text, today),
        )
    return Review(author=author, rating=rating, text=text, date=today, source="user")


def reviews_for(product_ids: list[str]) -> dict[str, list[Review]]:
    """Buyer reviews per product id, newest first."""
    if not product_ids:
        return {}
    marks = ",".join("?" * len(product_ids))
    with _connect() as conn:
        rows = conn.execute(
            f"SELECT product_id, author, rating, text, created_on FROM product_reviews"
            f" WHERE product_id IN ({marks}) ORDER BY id DESC",
            product_ids,
        ).fetchall()
    out: dict[str, list[Review]] = {}
    for pid, author, rating, text, created in rows:
        out.setdefault(pid, []).append(
            Review(author=author, rating=rating, text=text, date=created, source="user"))
    return out
