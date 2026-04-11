"""
Market data service: fetches real-time and historical data from
yFinance (free, no key) and Alpha Vantage (API key required).
Includes caching to respect rate limits.
"""
import os
import time
import logging
from typing import Dict, Any, Optional, List
from functools import lru_cache
from datetime import datetime, timedelta

import yfinance as yf
import requests
import pandas as pd
from src.utils.helpers import get_env

logger = logging.getLogger(__name__)

# ─── Simple in-memory cache ───────────────────────────────────────────────────
_cache: Dict[str, Dict[str, Any]] = {}
CACHE_TTL_SECONDS = 300  # 5 minutes


def _get_cached(key: str) -> Optional[Dict[str, Any]]:
    """Return cached data if fresh, else None."""
    entry = _cache.get(key)
    if entry and (time.time() - entry["timestamp"]) < CACHE_TTL_SECONDS:
        return entry["data"]
    return None


def _set_cache(key: str, data: Dict[str, Any]) -> None:
    """Store data in cache with current timestamp."""
    _cache[key] = {"data": data, "timestamp": time.time()}


# ─── yFinance (primary, free) ─────────────────────────────────────────────────

class MarketDataService:
    """
    Unified market data service using yFinance and Alpha Vantage.
    Falls back gracefully when API keys are unavailable.
    """

    def __init__(self):
        # Prefer Streamlit secrets then environment variables
        self.alpha_vantage_key = get_env("ALPHA_VANTAGE_API_KEY")
        self.alpha_vantage_base = "https://www.alphavantage.co/query"

    # ── Stock Quote ──────────────────────────────────────────────────────────

    def get_stock_quote(self, ticker: str) -> Dict[str, Any]:
        """
        Fetch current stock quote for a ticker symbol.

        Returns dict with: ticker, price, change, change_pct, volume,
                           market_cap, pe_ratio, 52w_high, 52w_low,
                           company_name, sector, industry
        """
        cache_key = f"quote:{ticker.upper()}"
        cached = _get_cached(cache_key)
        if cached:
            return cached

        try:
            stock = yf.Ticker(ticker.upper())
            info = stock.info

            result = {
                "ticker": ticker.upper(),
                "company_name": info.get("longName", ticker.upper()),
                "price": info.get("currentPrice") or info.get("regularMarketPrice", 0),
                "previous_close": info.get("previousClose", 0),
                "change": round(
                    (info.get("currentPrice", 0) or 0) - (info.get("previousClose", 0) or 0), 2
                ),
                "change_pct": round(info.get("regularMarketChangePercent", 0) or 0, 2),
                "volume": info.get("regularMarketVolume", 0),
                "avg_volume": info.get("averageVolume", 0),
                "market_cap": info.get("marketCap", 0),
                "pe_ratio": info.get("trailingPE", None),
                "forward_pe": info.get("forwardPE", None),
                "52w_high": info.get("fiftyTwoWeekHigh", 0),
                "52w_low": info.get("fiftyTwoWeekLow", 0),
                "dividend_yield": round((info.get("dividendYield", 0) or 0) * 100, 2),
                "sector": info.get("sector", "N/A"),
                "industry": info.get("industry", "N/A"),
                "beta": info.get("beta", None),
                "source": "yFinance",
                "timestamp": datetime.now().isoformat(),
            }

            _set_cache(cache_key, result)
            return result

        except Exception as e:
            logger.error(f"Error fetching quote for {ticker}: {e}")
            return {
                "ticker": ticker.upper(),
                "error": str(e),
                "source": "yFinance",
                "timestamp": datetime.now().isoformat(),
            }

    # ── Multiple Quotes ───────────────────────────────────────────────────────

    def get_multiple_quotes(self, tickers: List[str]) -> Dict[str, Dict[str, Any]]:
        """Fetch quotes for multiple tickers."""
        return {ticker: self.get_stock_quote(ticker) for ticker in tickers}

    # ── Historical Data ───────────────────────────────────────────────────────

    def get_historical_data(
        self,
        ticker: str,
        period: str = "1y",
        interval: str = "1d",
    ) -> Optional[pd.DataFrame]:
        """
        Fetch historical OHLCV data.

        Args:
            ticker: Stock ticker symbol
            period: e.g., "1mo", "3mo", "6mo", "1y", "2y", "5y", "max"
            interval: e.g., "1d", "1wk", "1mo"

        Returns:
            DataFrame with columns: Open, High, Low, Close, Volume, or None on error
        """
        cache_key = f"hist:{ticker.upper()}:{period}:{interval}"
        cached = _get_cached(cache_key)
        if cached:
            return pd.DataFrame(cached)

        try:
            stock = yf.Ticker(ticker.upper())
            df = stock.history(period=period, interval=interval)
            if df.empty:
                return None
            df.index = df.index.strftime("%Y-%m-%d")
            _set_cache(cache_key, df.to_dict())
            return df
        except Exception as e:
            logger.error(f"Error fetching history for {ticker}: {e}")
            return None

    # ── Market Overview ───────────────────────────────────────────────────────

    def get_market_overview(self) -> Dict[str, Any]:
        """
        Fetch a snapshot of major market indices.

        Returns dict with S&P 500, NASDAQ, Dow Jones, and VIX data.
        """
        cache_key = "market_overview"
        cached = _get_cached(cache_key)
        if cached:
            return cached

        indices = {
            "S&P 500": "^GSPC",
            "NASDAQ": "^IXIC",
            "Dow Jones": "^DJI",
            "VIX (Fear Index)": "^VIX",
            "10-Year Treasury": "^TNX",
            "Gold": "GC=F",
            "Crude Oil": "CL=F",
        }

        result = {}
        for name, symbol in indices.items():
            try:
                ticker = yf.Ticker(symbol)
                info = ticker.fast_info
                price = getattr(info, "last_price", None) or getattr(info, "regularMarketPrice", 0)
                prev_close = getattr(info, "previous_close", None) or 0

                change = round(price - prev_close, 2) if price and prev_close else 0
                change_pct = round((change / prev_close * 100), 2) if prev_close else 0

                result[name] = {
                    "symbol": symbol,
                    "price": round(price, 2) if price else 0,
                    "change": change,
                    "change_pct": change_pct,
                    "direction": "▲" if change >= 0 else "▼",
                }
            except Exception as e:
                logger.warning(f"Could not fetch {name} ({symbol}): {e}")
                result[name] = {"symbol": symbol, "error": str(e)}

        result["timestamp"] = datetime.now().isoformat()
        _set_cache(cache_key, result)
        return result

    # ── Sector Performance ────────────────────────────────────────────────────

    def get_sector_performance(self) -> Dict[str, Any]:
        """Fetch performance of major S&P 500 sector ETFs."""
        cache_key = "sector_performance"
        cached = _get_cached(cache_key)
        if cached:
            return cached

        sectors = {
            "Technology": "XLK",
            "Healthcare": "XLV",
            "Financials": "XLF",
            "Consumer Discr.": "XLY",
            "Consumer Staples": "XLP",
            "Industrials": "XLI",
            "Energy": "XLE",
            "Utilities": "XLU",
            "Real Estate": "XLRE",
            "Materials": "XLB",
            "Communication": "XLC",
        }

        result = {}
        for sector_name, etf in sectors.items():
            try:
                ticker = yf.Ticker(etf)
                info = ticker.fast_info
                price = getattr(info, "last_price", None) or 0
                prev_close = getattr(info, "previous_close", None) or 0

                change_pct = round(((price - prev_close) / prev_close * 100), 2) if prev_close else 0
                result[sector_name] = {
                    "etf": etf,
                    "price": round(price, 2),
                    "change_pct": change_pct,
                    "direction": "▲" if change_pct >= 0 else "▼",
                }
            except Exception as e:
                logger.warning(f"Could not fetch sector {sector_name}: {e}")

        result["timestamp"] = datetime.now().isoformat()
        _set_cache(cache_key, result)
        return result

    # ── Alpha Vantage (enhanced data) ─────────────────────────────────────────

    def get_av_news_sentiment(self, ticker: str) -> Optional[Dict[str, Any]]:
        """
        Fetch news sentiment for a ticker using Alpha Vantage.
        Requires ALPHA_VANTAGE_API_KEY environment variable.
        """
        if not self.alpha_vantage_key:
            logger.info("Alpha Vantage API key not set, skipping news sentiment")
            return None

        cache_key = f"av_news:{ticker.upper()}"
        cached = _get_cached(cache_key)
        if cached:
            return cached

        try:
            params = {
                "function": "NEWS_SENTIMENT",
                "tickers": ticker.upper(),
                "apikey": self.alpha_vantage_key,
                "limit": 10,
            }
            response = requests.get(self.alpha_vantage_base, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            if "feed" in data:
                result = {
                    "ticker": ticker.upper(),
                    "articles": [
                        {
                            "title": article.get("title", ""),
                            "summary": article.get("summary", "")[:200] + "...",
                            "sentiment_score": article.get("overall_sentiment_score", 0),
                            "sentiment_label": article.get("overall_sentiment_label", ""),
                            "source": article.get("source", ""),
                            "time_published": article.get("time_published", ""),
                        }
                        for article in data["feed"][:5]
                    ],
                    "source": "Alpha Vantage",
                }
                _set_cache(cache_key, result)
                return result

        except Exception as e:
            logger.error(f"Alpha Vantage news error for {ticker}: {e}")

        return None
