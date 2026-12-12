"""Shared data models."""
from __future__ import annotations

from pydantic import BaseModel, Field


class Category(BaseModel):
    id: str
    name: str
    group: str | None = None  # department, e.g. "Electronics"
    subcategories: list[str] = Field(default_factory=list)


class Review(BaseModel):
    author: str
    rating: float | None = None  # 1-5
    title: str | None = None
    text: str
    date: str | None = None
    source: str  # "trustpilot", "user" (written on this site) or "demo"
    scope: str = "product"  # "product" = about this product, "brand" = about the company
    url: str | None = None


class SourceRating(BaseModel):
    """One source's rating for a product (or for the product's brand)."""
    source: str  # "amazon", "trustpilot", "user", "demo-marketplace", "demo-brand"
    label: str  # shown to people, e.g. "Amazon.in"
    rating: float | None = None  # out of 5
    count: int | None = None
    scope: str = "product"  # "product" or "brand"
    url: str | None = None
    note: str | None = None  # e.g. "brand not found on Trustpilot"


class Link(BaseModel):
    label: str
    url: str


class Product(BaseModel):
    id: str  # "amz-<ASIN>" or "demo-<hash>"
    category: str
    subcategory: str
    title: str
    brand: str | None = None
    price: float | None = None  # INR
    image: str | None = None
    specs: dict[str, str] = Field(default_factory=dict)
    features: list[str] = Field(default_factory=list)
    source: str  # where the product details came from: "amazon" or "demo"
    url: str | None = None  # the product's page at its source
    ratings: list[SourceRating] = Field(default_factory=list)
    reviews: list[Review] = Field(default_factory=list)
    links: list[Link] = Field(default_factory=list)  # "read more reviews on ..." links


class SourceStatus(BaseModel):
    id: str
    name: str
    status: str  # "connected", "not_configured", "link_only", "error", "demo"
    provides: str
    detail: str | None = None


# ---- LLM comparison output (used as a structured-output schema) ----

class ProductAnalysis(BaseModel):
    product_id: str
    title: str
    score: float = Field(description="0-10 overall score from the ratings and reviews given")
    summary: str = Field(description="2-3 sentences: what the ratings and reviews say about this product")
    pros: list[str]
    cons: list[str]
    red_flags: list[str] = Field(description="Serious issues: safety, fake product, frequent failures, refused warranty. Empty if none.")
    evidence: str = Field(description="One of: strong, moderate, thin — how much rating/review evidence there is")


class ProductComparison(BaseModel):
    products: list[ProductAnalysis]
    best_product_id: str
    runner_up_product_id: str | None = None
    best_value_product_id: str | None = Field(default=None, description="Best balance of price and quality, if different from the best")
    reasoning: str = Field(description="Why the best product wins, citing ratings, reviews and specs")


# ---- API request bodies ----

class NewReview(BaseModel):
    rating: int = Field(ge=1, le=5)
    text: str = Field(min_length=10, max_length=2000)
    author: str = Field(default="", max_length=60)


class CompareRequest(BaseModel):
    product_ids: list[str] = Field(min_length=2, max_length=6)
