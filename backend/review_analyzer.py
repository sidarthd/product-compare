"""Analyze and score customer reviews from Google Maps & vendor websites.

Used by both `google_places.py` (physical stores) and `vendor_prices.py` (online vendors)
so all three columns compare actual review text, sentiment, pros, and watch-outs—not just
star ratings alone.
"""
from __future__ import annotations

import re
from typing import Iterable

POSITIVE_THEMES: list[tuple[str, tuple[str, ...]]] = [
    ("Genuine / original", ("genuine", "original", "authentic", "legit", "sealed", "brand new")),
    ("Good quality", ("good quality", "great quality", "best quality", "awesome", "excellent", "durable", "sturdy", "superb", "love it", "satisfied", "happy with")),
    ("Fast delivery", ("fast delivery", "quick delivery", "on time", "timely", "same day", "next day", "prompt delivery", "speedy")),
    ("Helpful staff / service", ("helpful", "polite", "friendly", "courteous", "knowledgeable", "great service", "good service", "cooperative", "well behaved")),
    ("Value for money", ("value for money", "worth", "reasonable price", "affordable", "best price", "good price", "great deal", "discount")),
    ("Well packaged", ("well packed", "good packaging", "securely packed", "intact")),
    ("Smooth support / warranty", ("warranty", "replacement", "easy return", "hassle free", "responsive support", "after sales")),
]

NEGATIVE_THEMES: list[tuple[str, tuple[str, ...]]] = [
    ("Fake / authenticity concern", ("fake", "duplicate", "counterfeit", "knockoff", "used product", "refurbished sold as new", "scam", "fraud")),
    ("Damaged / defective", ("damaged", "defective", "broken", "not working", "stopped working", "faulty", "dead on arrival", "poor quality", "worst quality")),
    ("Delivery delay", ("late delivery", "delayed", "never delivered", "delivery issue", "slow delivery", "took weeks")),
    ("Support / refund issue", ("no refund", "refund issue", "rude", "unhelpful", "no response", "worst service", "bad service", "harassment", "refused warranty")),
    ("Overpriced / hidden charges", ("overpriced", "too expensive", "extra charge", "hidden charge", "cheated")),
    ("Poor packaging", ("bad packaging", "torn box", "open box", "unsealed")),
]

_POS_WORDS = {
    "good", "great", "excellent", "awesome", "amazing", "best", "nice", "genuine",
    "original", "authentic", "fast", "quick", "helpful", "polite", "friendly",
    "worth", "satisfied", "happy", "recommended", "recommend", "reliable", "smooth",
    "superb", "love", "loved", "clean", "neat", "prompt", "affordable", "legit",
}
_NEG_WORDS = {
    "bad", "worst", "poor", "terrible", "horrible", "awful", "fake", "duplicate",
    "scam", "fraud", "damaged", "defective", "broken", "rude", "unhelpful", "slow",
    "delayed", "late", "waste", "disappointed", "overpriced", "pathetic", "useless",
    "cheated", "avoid", "never", "dirty", "faulty",
}
_NEGATIONS = {"not", "no", "never", "hardly", "barely", "dont", "don't", "didnt", "didn't", "isnt", "isn't"}


def _clean_text(s: str) -> str:
    return " ".join((s or "").split())


def _text_sentiment(text: str) -> float:
    """Return a 1.0..5.0 sentiment score from review text."""
    low = text.lower()
    tokens = re.findall(r"[a-z']+", low)
    if not tokens:
        return 3.5
    pos = 0.0
    neg = 0.0
    for i, tok in enumerate(tokens):
        prev = tokens[i - 1] if i > 0 else ""
        negated = prev in _NEGATIONS or (i > 1 and tokens[i - 2] in _NEGATIONS)
        if tok in _POS_WORDS:
            if negated:
                neg += 1.0
            else:
                pos += 1.0
        elif tok in _NEG_WORDS:
            if negated:
                pos += 0.5
            else:
                neg += 1.2
    if pos == 0 and neg == 0:
        return 3.6
    ratio = (pos + 0.5) / (pos + neg + 1.0)
    return round(1.0 + 4.0 * ratio, 2)


def bayesian_score(rating: float | None, count: int | None, prior: float = 3.8, weight: int = 25) -> float:
    if rating is None or rating <= 0:
        return 0.0
    c = max(0, int(count or 0))
    return round((prior * weight + rating * c) / (weight + c), 3)


def analyze_reviews(
    reviews: Iterable[dict],
    overall_rating: float | None = None,
    rating_count: int | None = None,
) -> dict:
    """Analyze a list of review dicts (`author`, `rating`, `text`, `date`, `source`)
    and return summary, pros, cons, sentiment_score, combined_score, and top snippets."""
    cleaned: list[dict] = []
    seen_texts: set[str] = set()
    for r in reviews:
        txt = _clean_text(str(r.get("text") or ""))
        if len(txt) < 12:
            continue
        key = txt[:100].lower()
        if key in seen_texts:
            continue
        seen_texts.add(key)
        r_val = r.get("rating")
        try:
            r_num = float(r_val) if r_val is not None else None
            if r_num is not None and not (0.5 <= r_num <= 5.0):
                r_num = None
        except (TypeError, ValueError):
            r_num = None
        cleaned.append({
            "author": _clean_text(str(r.get("author") or "Customer"))[:50],
            "rating": r_num,
            "text": txt[:260] + ("…" if len(txt) > 260 else ""),
            "date": _clean_text(str(r.get("date") or ""))[:32] or None,
            "source": _clean_text(str(r.get("source") or ""))[:60] or None,
        })

    bayes = bayesian_score(overall_rating, rating_count)

    if not cleaned:
        return {
            "review_score": bayes,
            "review_sentiment": None,
            "review_summary": None,
            "review_pros": [],
            "review_cons": [],
            "reviews": [],
            "reviews_analyzed": 0,
        }

    sentiments: list[float] = []
    pros: list[str] = []
    cons: list[str] = []
    for item in cleaned:
        txt_score = _text_sentiment(item["text"])
        if item["rating"] is not None:
            sentiments.append(0.6 * item["rating"] + 0.4 * txt_score)
        else:
            sentiments.append(txt_score)
        low = item["text"].lower()
        for label, kws in POSITIVE_THEMES:
            if label not in pros and any(kw in low for kw in kws):
                pros.append(label)
        for label, kws in NEGATIVE_THEMES:
            if label not in cons and any(kw in low for kw in kws):
                cons.append(label)

    avg_sent = round(sum(sentiments) / len(sentiments), 2)
    # Combined score: weighs star rating volume (68%) + actual review text sentiment (32%)
    # with a small penalty if multiple negative red-flag themes appear.
    penalty = min(0.35, 0.12 * len(cons))
    if bayes > 0:
        combined = round(max(0.0, 0.68 * bayes + 0.32 * avg_sent - penalty), 3)
    else:
        combined = round(max(0.0, avg_sent - penalty), 3)

    if avg_sent >= 4.0 and not cons:
        tone = "Mostly positive reviews"
    elif avg_sent >= 3.4 and cons:
        tone = "Mixed reviews"
    elif avg_sent < 3.4:
        tone = "Cautionary reviews"
    else:
        tone = "Balanced reviews"

    parts = [f"{tone} ({len(cleaned)} compared)"]
    if pros:
        parts.append("Pros: " + ", ".join(pros[:2]))
    if cons:
        parts.append("Watch-outs: " + ", ".join(cons[:2]))
    summary = " · ".join(parts)

    return {
        "review_score": combined,
        "review_sentiment": avg_sent,
        "review_summary": summary,
        "review_pros": pros[:3],
        "review_cons": cons[:2],
        "reviews": cleaned[:3],
        "reviews_analyzed": len(cleaned),
    }
