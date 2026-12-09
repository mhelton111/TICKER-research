"""Read-only Yahoo Finance snapshot utilities for the research tab.

The portfolio decision remains point-in-time and file-backed. This module is an
on-demand research convenience: it records retrieval time, source endpoint,
available fields, and limitations, and it never changes an allocation.
"""
from __future__ import annotations

from datetime import datetime, timezone
import json
from statistics import median
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import yfinance as yf


YAHOO_CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
TICKERS = ("LLY", "NVO", "AMGN")


def _number(value):
    """Return a finite positive number, otherwise None."""
    if isinstance(value, (int, float)) and value > 0:
        return float(value)
    return None


def _get_json(url: str) -> dict:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0 (educational research app)"})
    with urlopen(request, timeout=12) as response:  # nosec B310: fixed HTTPS Yahoo endpoint
        return json.loads(response.read().decode("utf-8"))


def _quote_from_chart(ticker: str) -> dict:
    """Fallback for price-only Yahoo access when quote fields are unavailable."""
    url = YAHOO_CHART_URL.format(ticker=ticker) + "?" + urlencode({"range": "5d", "interval": "1d"})
    payload = _get_json(url)
    meta = payload["chart"]["result"][0]["meta"]
    return {
        "ticker": ticker,
        "name": meta.get("longName") or meta.get("shortName") or ticker,
        "price": _number(meta.get("regularMarketPrice")) or _number(meta.get("previousClose")),
        "market_time": meta.get("regularMarketTime"),
        "currency": meta.get("currency"),
        "exchange": meta.get("exchangeName"),
        "trailing_pe": None,
        "forward_pe": None,
        "market_cap": None,
        "source_url": url,
        "field_status": "Price-only fallback; Yahoo did not provide quote valuation fields.",
    }


def _quote_from_yfinance(ticker: str) -> dict:
    """Get Yahoo Finance fields through yfinance's cookie/crumb-aware adapter."""
    info = yf.Ticker(ticker).get_info()
    return {
        "ticker": ticker,
        "name": info.get("longName") or info.get("shortName") or ticker,
        "price": _number(info.get("regularMarketPrice")) or _number(info.get("currentPrice")),
        "market_time": info.get("regularMarketTime"),
        "currency": info.get("currency"),
        "exchange": info.get("exchange"),
        "trailing_pe": _number(info.get("trailingPE")),
        "forward_pe": _number(info.get("forwardPE")),
        "market_cap": _number(info.get("marketCap")),
        "source_url": f"https://finance.yahoo.com/quote/{ticker}",
        "field_status": "Yahoo Finance fields returned through the yfinance adapter.",
    }


def peer_summary(quotes: list[dict]) -> dict:
    """Calculate a transparent LLY-versus-peer P/E screen from available fields."""
    by_ticker = {quote["ticker"]: quote for quote in quotes}
    peers = [by_ticker[ticker] for ticker in ("NVO", "AMGN") if by_ticker.get(ticker)]
    peer_pes = [quote["trailing_pe"] for quote in peers if quote.get("trailing_pe")]
    lly = by_ticker.get("LLY")
    peer_median = median(peer_pes) if peer_pes else None
    lly_pe = lly.get("trailing_pe") if lly else None
    premium = (lly_pe / peer_median - 1) if lly_pe and peer_median else None
    return {
        "peer_tickers": [quote["ticker"] for quote in peers],
        "peer_median_trailing_pe": peer_median,
        "lly_trailing_pe": lly_pe,
        "lly_premium_to_peer_median": premium,
        "calculation": "LLY trailing P/E / median available trailing P/E of NVO and AMGN - 1.",
        "limitations": (
            "This is a screen, not a formal valuation. Trailing P/E can be unavailable or not comparable across "
            "issuers because accounting, currency, capital structure, growth, pipeline, and one-time items differ. "
            "Share prices themselves are never compared directly."
        ),
    }


def fetch_yahoo_snapshot(tickers: tuple[str, ...] = TICKERS) -> dict:
    """Fetch a best-effort Yahoo snapshot without affecting portfolio controls."""
    retrieved_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    quotes: list[dict] = []
    errors: list[str] = []
    for ticker in tickers:
        try:
            quotes.append(_quote_from_yfinance(ticker))
        except Exception as error:
            errors.append(f"{ticker} Yahoo valuation fields: {type(error).__name__}: {error}")
            try:
                quotes.append(_quote_from_chart(ticker))
            except Exception as fallback_error:
                errors.append(f"{ticker} price fallback: {type(fallback_error).__name__}: {fallback_error}")
    return {
        "retrieved_at_utc": retrieved_at,
        "provider": "Yahoo Finance",
        "quote_request_url": "https://finance.yahoo.com/quote/{ticker} (retrieved through yfinance; per-ticker URL shown below)",
        "quotes": quotes,
        "peer_summary": peer_summary(quotes),
        "errors": errors,
        "decision_effect": "None. This live research snapshot cannot change the saved DCF, AI-review cap, policy grid, portfolio weights, or committee action.",
    }
