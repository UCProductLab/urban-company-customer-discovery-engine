"""Live external material price research (optional, key-gated).

Searches Indian retailer/manufacturer listings via a web-search provider
(Brave Search API preferred — supports country=IN targeting — or Tavily)
and extracts *validated* listed prices for one exact product type.

Safety contract:
- No API key configured -> status "not_configured"; never pretend a
  search happened and never fabricate listings or URLs.
- Provider/HTTP failures -> status "error"; empty or uncomparable
  results -> status "empty". Callers must fall back honestly.
- Only listings whose title/snippet contain every required product
  token, carry a plausible INR price, and are single-unit (no packs)
  are returned as comparable. Prices are the listings' own stated
  prices (MRP-marked amounts skipped), never model estimates.
- Results are cached in-process for CACHE_TTL_SECONDS; the retrieval
  date is always reported alongside cached data.

Keys are read from environment variables or .streamlit/secrets.toml
(BRAVE_SEARCH_API_KEY / TAVILY_API_KEY) and are never returned to UI.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent

TIMEOUT_SECONDS = 20
CACHE_TTL_SECONDS = 6 * 60 * 60
MAX_RESULTS = 10
MAX_LISTINGS = 5
MIN_PRICE_INR = 50
MAX_PRICE_INR = 500000

_PREFERRED_RETAILER_HINTS = (
    "amazon.in", "flipkart.com", "moglix.com", "indiamart.com",
    "industrybuying.com", "home-run.co", "orchid", "godrej", "havells",
    "legrand", "anchor", "hettich", "hafele", "jaquar", "hindware",
    "parryware", "yale", "dorset", "ebco", "eurekaforbes",
)

_RETAILER_NAMES = {
    "amazon.in": "Amazon India",
    "flipkart.com": "Flipkart",
    "moglix.com": "Moglix",
    "indiamart.com": "IndiaMART",
    "industrybuying.com": "IndustryBuying",
    "home-run.co": "HomeRun",
}

_CACHE = {}
_PRICE_RE = re.compile(r"(?:₹|Rs\.?|INR)\s*([\d][\d,]*)(?:\.(\d{2}))?", re.I)
_PACK_RE = re.compile(r"\bpack of\s*(\d+)|\bset of\s*(\d+)", re.I)


def clear_cache():
    _CACHE.clear()


def _parse_secrets_toml(path):
    """Mirror of ai_guide_logic._parse_secrets_toml pattern (all keys)."""
    try:
        text = path.read_text(encoding="utf-8-sig")
    except OSError:
        return {}
    values = {}
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#") or "=" not in stripped:
            continue
        key, _, value = stripped.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value:
            values[key] = value
    return values


def find_search_credentials():
    """Return (provider, api_key, source_label); provider None if absent."""
    for env_name, provider in (
        ("BRAVE_SEARCH_API_KEY", "brave"),
        ("TAVILY_API_KEY", "tavily"),
    ):
        if os.environ.get(env_name):
            return provider, os.environ[env_name], "environment variable"
    for path in (
        HERE / ".streamlit" / "secrets.toml",
        Path.cwd() / ".streamlit" / "secrets.toml",
    ):
        values = _parse_secrets_toml(path)
        if values.get("BRAVE_SEARCH_API_KEY"):
            return "brave", values["BRAVE_SEARCH_API_KEY"], "secrets file"
        if values.get("TAVILY_API_KEY"):
            return "tavily", values["TAVILY_API_KEY"], "secrets file"
    return None, None, "not found"


def _get_json(url, headers):
    request = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) UrbanEaseAdvisor/0.1",
            **headers,
        },
        method="GET",
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.loads(response.read().decode("utf-8", errors="replace"))


def _post_json(url, payload, headers):
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) UrbanEaseAdvisor/0.1",
            **headers,
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.loads(response.read().decode("utf-8", errors="replace"))


def _brave_results(query, api_key):
    params = {
        "q": query,
        "country": "IN",
        "search_lang": "en",
        "count": str(MAX_RESULTS),
        "safesearch": "moderate",
        "text_decorations": "false",
    }
    url = "https://api.search.brave.com/res/v1/web/search?" + urllib.parse.urlencode(params)
    data = _get_json(url, {"X-Subscription-Token": api_key})
    results = []
    for item in ((data.get("web") or {}).get("results") or []):
        snippet = item.get("description") or ""
        extra = item.get("extra_snippets") or []
        if extra:
            snippet = snippet + " " + " ".join(str(x) for x in extra[:3])
        results.append({
            "title": str(item.get("title") or ""),
            "url": str(item.get("url") or ""),
            "snippet": snippet,
        })
    return results


def _tavily_results(query, api_key):
    data = _post_json(
        "https://api.tavily.com/search",
        {
            "query": query,
            "max_results": MAX_RESULTS,
            "search_depth": "basic",
            "include_answer": False,
            "include_raw_content": False,
        },
        {"Authorization": f"Bearer {api_key}"},
    )
    results = []
    for item in (data.get("results") or []):
        results.append({
            "title": str(item.get("title") or ""),
            "url": str(item.get("url") or ""),
            "snippet": str(item.get("content") or ""),
        })
    return results


def _retailer_name(url):
    try:
        host = (urllib.parse.urlparse(url).hostname or "").lower()
    except ValueError:
        return "Unknown retailer"
    for domain, name in _RETAILER_NAMES.items():
        if host == domain or host.endswith("." + domain):
            return name
    return host


def retailer_name_for_url(url):
    """Public compact retailer/manufacturer display name for a source URL."""
    return _retailer_name(url)


def _extract_price_inr(text):
    """First plausible selling price in text; MRP-marked amounts skipped."""
    for match in _PRICE_RE.finditer(text or ""):
        window = text[max(0, match.start() - 30):match.start()].lower()
        if "mrp" in window:
            continue
        try:
            amount = int(match.group(1).replace(",", ""))
        except ValueError:
            continue
        if MIN_PRICE_INR <= amount <= MAX_PRICE_INR:
            return amount
    return None


def _is_pack_listing(text):
    for match in _PACK_RE.finditer(text or ""):
        qty = match.group(1) or match.group(2)
        if qty and int(qty) > 1:
            return True
    return False


def _comparable(title, snippet, required_tokens):
    haystack = f"{title} {snippet}".lower()
    return all(tok.lower() in haystack for tok in required_tokens)


def _range_summary(prices):
    ordered = sorted(prices)
    n = len(ordered)
    median = ordered[n // 2] if n % 2 == 1 else (ordered[n // 2 - 1] + ordered[n // 2]) / 2
    return {
        "min_inr": ordered[0],
        "max_inr": ordered[-1],
        "median_inr": median,
        "n": n,
    }


def search_material_prices(product_query, required_tokens=None):
    """Live-search comparable retailer listings for one product type.

    Returns {"status", "provider", "retrieved_on", "listings", "range",
    "error"} where status is one of ok|not_configured|error|empty.
    Listings are validated comparable single-unit priced results only.
    """
    required_tokens = [t for t in (required_tokens or []) if t]
    provider, api_key, _source = find_search_credentials()
    today = date.today().isoformat()
    if not provider:
        return {
            "status": "not_configured", "provider": None,
            "retrieved_on": today, "listings": [], "range": None,
            "error": "no search API key configured",
        }
    query = f"{product_query} price India buy online"
    cache_key = (provider, query.lower(), tuple(sorted(t.lower() for t in required_tokens)))
    cached = _CACHE.get(cache_key)
    if cached and time.monotonic() - cached[0] < CACHE_TTL_SECONDS:
        return cached[1]

    try:
        if provider == "brave":
            raw_results = _brave_results(query, api_key)
        else:
            raw_results = _tavily_results(query, api_key)
    except urllib.error.HTTPError as exc:
        result = {
            "status": "error", "provider": provider, "retrieved_on": today,
            "listings": [], "range": None, "error": f"HTTP {exc.code}",
        }
        return result
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
        result = {
            "status": "error", "provider": provider, "retrieved_on": today,
            "listings": [], "range": None, "error": str(exc)[:120],
        }
        return result

    listings = []
    seen = set()
    for index, item in enumerate(raw_results):
        title = (item.get("title") or "").strip()
        url = (item.get("url") or "").strip()
        snippet = (item.get("snippet") or "").strip()
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            continue
        if required_tokens and not _comparable(title, snippet, required_tokens):
            continue
        combined = f"{title} {snippet}"
        if _is_pack_listing(combined):
            continue
        price = _extract_price_inr(combined)
        if price is None:
            continue
        retailer = _retailer_name(url)
        dedupe_key = (parsed.netloc.lower(), price, title.lower()[:60])
        if dedupe_key in seen:
            continue
        seen.add(dedupe_key)
        host = (parsed.hostname or "").lower()
        preferred = any(hint in host for hint in _PREFERRED_RETAILER_HINTS)
        listings.append({
            "retailer": retailer,
            "title": title[:140],
            "price_inr": price,
            "price_label": f"₹{price:,}",
            "url": url,
            "specification": snippet[:220],
            "_rank": (0 if preferred else 1, index),
        })
    listings.sort(key=lambda l: l["_rank"])
    listings = listings[:MAX_LISTINGS]
    for listing in listings:
        listing.pop("_rank", None)
    if not listings:
        result = {
            "status": "empty", "provider": provider, "retrieved_on": today,
            "listings": [], "range": None,
            "error": "no comparable priced listings found",
        }
    else:
        result = {
            "status": "ok", "provider": provider, "retrieved_on": today,
            "listings": listings,
            "range": _range_summary([l["price_inr"] for l in listings]),
            "error": None,
        }
    _CACHE[cache_key] = (time.monotonic(), result)
    return result
