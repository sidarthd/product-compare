# Product Compare 2.1

A website for buyers in India:

1. pick a **category** and a **sub-category** from two dropdowns (e.g. Smartphones → 5G Smartphone 8GB RAM),
   and optionally a **city**,
2. the search results start with the **top 5 vendors**:
   * **best-rated shops on Google** (Google Places API): rating, number of ratings, address, phone, website, Maps link,
   * **lowest prices online**, found by a web search that Claude runs, each linked to the seller's page,
3. below that, the app **imports matching products** with their details, specs, prices, ratings and reviews,
4. pick 2–6 products and see **price and specs** side by side, plus **ratings from every source**,
5. **AI comparison** (Claude) reads the specs, prices, ratings and reviews and picks the best product
   (and the best value), showing the reviews it compared,
6. buyers can **rate & review** products on this site; those reviews are included in later comparisons.

## Where the data comes from

Only official APIs are used. No website is scraped: Amazon, Trustpilot and MouthShut all
forbid automated extraction of their content in their terms.

| Source | How | What you get | What you need |
|---|---|---|---|
| **Google** | Places API (New), Text Search (official) | Top-rated shops for the category in the chosen city: Google rating, number of ratings, address, phone, website, Maps link. **No prices**: Google has no public API for shop prices. | A Google Cloud API key with "Places API (New)" enabled (billing account required) |
| **Lowest prices** | Claude's web search tool (Anthropic API) | Current online prices from Indian sellers, each with a link to the page it came from | `ANTHROPIC_API_KEY` (web searches are billed per search on top of tokens) |
| **Amazon.in** | Creators API (official; replaced PA-API 5.0 in 2026) | Title, brand, features, technical details, price, image, product link, **star rating and rating count** | An Amazon Associates account approved for the Creators API |
| **Trustpilot** | Official API | **Brand** TrustScore and latest brand reviews (Trustpilot reviews are about companies, not single products) | A Trustpilot API key |
| **MouthShut** | Link only | A "Search MouthShut" link on every product | Nothing. MouthShut has no public API, so its reviews cannot be imported |
| **This site** | Your buyers | Star ratings and review text | Nothing |
| **Demo** | Built in | Fictional products, ratings and reviews, marked **DEMO** | Used automatically while Amazon is not connected |

Limits to know about:
* **Google doesn't provide prices.** Its Custom Search API is closed to new customers and shuts down on
  1 January 2027, and there is no public API for Google Shopping results. Scraping Google's result pages
  breaks Google's terms, so the app doesn't do it. Prices come from Claude's web search instead.
* **Web-search prices can be out of date** (search snippets lag behind price changes). Every price links
  to the seller's page, and the app drops any offer whose link wasn't among the search results, so the
  model can't invent a seller or a URL. Buyers should still check the price before paying.
* Shops are ranked by Google rating **adjusted for the number of ratings**, so a 5.0 from 3 people ranks
  below a 4.6 from 2,000 people. Closed shops are left out.
* **Amazon's API does not return review text**, only the star rating and the number of ratings.
  Each product links to its Amazon page so buyers can read the reviews there.
* Trustpilot ratings are shown as **brand** ratings (company service and support), separate from
  product ratings, and the AI is told to weigh them that way.
* To import reviews from MouthShut or other review sites, you need a data agreement with them.

## How to run it

You need **Python 3.10 or newer**.

1. Unzip and open a terminal in the `product-compare-v2.0` folder.
2. Create a virtual environment and install the dependencies:

   macOS / Linux:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

   Windows (PowerShell):
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. (Optional) set your keys in the same terminal. Every one is optional: without them the app
   runs with DEMO products and a star-rating ranking instead of the AI.

   macOS / Linux:
   ```bash
   export ANTHROPIC_API_KEY=sk-ant-...               # AI comparison + lowest-price search
   export GOOGLE_MAPS_API_KEY=...                    # top-rated shops from Google
   export AMAZON_CREDENTIAL_ID=amzn1.application-oa2-client...
   export AMAZON_CREDENTIAL_SECRET=amzn1.oa2-cs.v1...
   export AMAZON_PARTNER_TAG=yourtag-21              # your Associates tracking ID
   export TRUSTPILOT_API_KEY=...
   ```
   Windows (PowerShell): `$env:ANTHROPIC_API_KEY="sk-ant-..."` and so on.

4. Start the server:
   ```bash
   uvicorn backend.app:app --reload --port 8002
   ```

5. Open http://127.0.0.1:8002. The footer should say **Version 2.1**. The coloured chips above
   the product list show which sources are connected.

If you see `[Errno 48] Address already in use`, an older copy is still running on that port:
use another port (`--port 8003`) or stop the old one with Ctrl+C in its terminal.

### Getting the keys

* **Anthropic**: run `ant auth login` (browser sign-in, no key to copy), or create a key at
  https://console.anthropic.com → API keys.
* **Google**: in Google Cloud Console create a project, enable billing, enable **Places API (New)**,
  then APIs & Services → Credentials → Create API key. Restrict the key to Places API (New).
* **Amazon Creators API**: sign up for Amazon Associates India (affiliate-program.amazon.in), then
  in Associates Central open Tools → Creators API and create credentials. Amazon only grants API
  access to Associates accounts that meet its eligibility rules (typically recent qualifying sales),
  and its licence requires showing Amazon prices with a link back to Amazon.
* **Trustpilot**: apply for an API key at developers.trustpilot.com.

## All settings

| Variable | Default | Meaning |
|---|---|---|
| `ANTHROPIC_API_KEY` | unset | Turns on the AI comparison |
| `CLAUDE_MODEL` | `claude-opus-5-5` | Model used for the AI comparison |
| `AMAZON_CREDENTIAL_ID` / `AMAZON_CREDENTIAL_SECRET` / `AMAZON_PARTNER_TAG` | unset | Turn on Amazon import (all three needed) |
| `AMAZON_MARKETPLACE` | `www.amazon.in` | Amazon marketplace |
| `AMAZON_TOKEN_URL` | `https://api.amazon.co.uk/auth/o2/token` | Token endpoint (credential version 3.x for Europe, Middle East and India) |
| `AMAZON_API_BASE` | `https://creatorsapi.amazon` | Creators API host |
| `GOOGLE_MAPS_API_KEY` | unset | Turns on top-rated shops from Google (otherwise fictional DEMO shops) |
| `GOOGLE_PLACES_API_BASE` | `https://places.googleapis.com` | Places API host |
| `TRUSTPILOT_API_KEY` | unset | Turns on Trustpilot brand ratings and reviews |
| `TRUSTPILOT_API_BASE` | `https://api.trustpilot.com` | Trustpilot API host |
| `BRAND_DOMAINS_FILE` | `data/brand_domains.json` | Brand → website domain, used to find the brand on Trustpilot (otherwise `<brand>.com` is tried) |
| `REVIEWS_DB` | `data/user_reviews.db` | SQLite file for buyers' reviews (created on first use) |

## Important: check the Amazon connector with your account

The Amazon connector (`backend/sources/amazon.py`) was written from Amazon's published overview
of the Creators API, **without a live account to test against**. It was tested only against a
local mock. If Amazon's exact request or response field names differ, the Products page shows
"Amazon import failed (...)" and falls back to DEMO products, and the Amazon chip turns red with
the error. The field names are kept together in `RESOURCES`, `_search_body` and `_parse_item`, so
they are quick to adjust against Amazon's API reference (Associates Central → Creators API docs).
The same applies, to a lesser degree, to the Trustpilot connector.

## Layout

```
backend/
  app.py              FastAPI routes + serves the frontend
  catalogue.py        Categories and sub-categories (63 categories, 180 sub-categories); edit to add more
  sources/
    __init__.py       Which sources are connected; imports products and merges ratings + reviews
    amazon.py         Amazon.in Creators API client (products, specs, price, star rating)
    trustpilot.py     Trustpilot API client (brand TrustScore and reviews)
    google_places.py  Google Places API client (top-rated shops)
    demo.py           Fictional DEMO products used when Amazon is not connected
  vendor_prices.py    Lowest online prices via Claude's web search tool, with link checking
  review_ai.py        Claude comparison (structured output) + rating-based fallback
  reviews_store.py    SQLite storage for buyers' ratings and reviews
  models.py           Pydantic models
data/
  brand_domains.json  Brand → domain hints for Trustpilot (edit freely)
frontend/             index.html, app.js, styles.css (no build step)
```

## API

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/categories` | Categories with their sub-categories |
| GET | `/api/sources` | Which data sources are connected |
| GET | `/api/cities` | City list |
| GET | `/api/vendors/stores?category=&subcategory=&city=` | Top 5 shops by Google rating |
| GET | `/api/vendors/prices?category=&subcategory=&city=` | Top 5 lowest online prices with seller links |
| GET | `/api/products?category=&subcategory=` | Imported products with ratings and reviews |
| POST | `/api/compare` `{product_ids:[...]}` | Price/spec table and ratings-by-source table |
| POST | `/api/compare/ai` `{product_ids:[...]}` | AI verdict, per-product analysis, and `compared`: the ratings and reviews analysed |
| GET | `/api/products/{id}/reviews` | All ratings and reviews for one product |
| POST | `/api/products/{id}/reviews` `{rating:1-5, text, author?}` | Publish a buyer review (10–2000 characters) |
| GET | `/api/version` | Running version |

Interactive API docs: http://127.0.0.1:8002/docs

## How the AI comparison works

`review_ai.py` sends every selected product's price, specs, features, ratings (marked as
product-level or brand-level, with the number of ratings) and reviews to Claude in one request.
Claude returns a validated JSON object: a 0–10 score, summary, pros, cons, red flags and an
evidence strength for each product, plus the best product, runner-up, best value, and its reasoning.

Safeguards:
* reviews are wrapped in `<reviews>` tags, HTML-escaped, and treated as untrusted data
  (prompt-injection guard),
* product IDs the model returns are checked against the request,
* server-side refusal fallbacks are on (`fallbacks="default"`), and the page says which model answered,
* any API failure falls back to a ranking by star ratings weighted by number of ratings.

## Not built yet

Buyer logins, verified-purchase checks, moderation and spam protection for buyer reviews;
editing or deleting a review. Add these before running the site publicly.
