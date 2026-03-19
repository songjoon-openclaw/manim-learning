#!/usr/bin/env python3
"""
Fallback Manager - Search API Fallback Chain
Manages fallback chain: Tavily → Brave → Web Scraping
"""

import json
from typing import Any, Callable
from dataclasses import dataclass


@dataclass
class SearchResult:
    """Standardized search result container."""
    success: bool
    provider: str
    query: str
    data: dict[str, Any]
    error: str | None = None


class SearchProvider:
    """Abstract base for search providers."""

    def __init__(self, name: str):
        self.name = name
        self._next: SearchProvider | None = None

    def set_next(self, provider: "SearchProvider") -> "SearchProvider":
        """Set the next provider in the chain."""
        self._next = provider
        return provider

    def search(self, query: str, **kwargs) -> SearchResult:
        """Search with fallback to next provider."""
        raise NotImplementedError

    def _try_next(self, query: str, error: str, **kwargs) -> SearchResult:
        """Try next provider in chain."""
        if self._next:
            return self._next.search(query, **kwargs)
        return SearchResult(
            success=False,
            provider=self.name,
            query=query,
            data={},
            error=f"All providers failed. Last error: {error}"
        )


class TavilyProvider(SearchProvider):
    """Tavily search provider wrapper."""

    def __init__(self, api_key: str | None = None):
        super().__init__("tavily")
        self._tavily = None
        self._api_key = api_key

    def _init_tavily(self):
        """Lazy initialization of Tavily client."""
        if self._tavily is None:
            try:
                from tavily_search import TavilySearch
                self._tavily = TavilySearch(api_key=self._api_key)
            except ImportError:
                # Try relative import
                from .tavily_search import TavilySearch
                self._tavily = TavilySearch(api_key=self._api_key)
        return self._tavily

    def search(self, query: str, **kwargs) -> SearchResult:
        """Search using Tavily with fallback."""
        try:
            tavily = self._init_tavily()

            if not tavily.is_available:
                return self._try_next(query, "Tavily not available", **kwargs)

            result = tavily.search(query, **kwargs)
            return SearchResult(
                success=True,
                provider="tavily",
                query=query,
                data=result
            )

        except Exception as e:
            return self._try_next(query, str(e), **kwargs)


class BraveProvider(SearchProvider):
    """Brave search provider wrapper."""

    def __init__(self, api_key: str | None = None):
        super().__init__("brave")
        self._api_key = api_key or self._load_api_key()

    def _load_api_key(self) -> str | None:
        """Load Brave API key from environment."""
        import os
        return os.environ.get("BRAVE_API_KEY")

    def _is_available(self) -> bool:
        """Check if Brave API is configured."""
        import os
        return bool(self._api_key or os.environ.get("BRAVE_API_KEY"))

    def search(self, query: str, **kwargs) -> SearchResult:
        """Search using Brave API with fallback."""
        try:
            if not self._is_available():
                return self._try_next(query, "Brave API key not configured", **kwargs)

            # Brave search implementation using requests
            import requests

            api_key = self._api_key or os.environ.get("BRAVE_API_KEY")
            headers = {
                "X-Subscription-Token": api_key,
                "Accept": "application/json"
            }

            params = {
                "q": query,
                "count": kwargs.get("max_results", 5),
            }

            # Add freshness filter if specified
            if time_range := kwargs.get("time_range"):
                freshness_map = {
                    "day": "pd",
                    "week": "pw",
                    "month": "pm",
                }
                if time_range in freshness_map:
                    params["freshness"] = freshness_map[time_range]

            response = requests.get(
                "https://api.search.brave.com/res/v1/web/search",
                headers=headers,
                params=params,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()

            # Standardize response
            results = self._standardize_response(data, query)

            return SearchResult(
                success=True,
                provider="brave",
                query=query,
                data=results
            )

        except Exception as e:
            return self._try_next(query, str(e), **kwargs)

    def _standardize_response(self, response: dict, query: str) -> dict[str, Any]:
        """Standardize Brave response to common format."""
        web_results = response.get("web", {}).get("results", [])

        return {
            "query": query,
            "provider": "brave",
            "success": True,
            "answer": "",  # Brave doesn't provide AI summary
            "results": [
                {
                    "title": r.get("title", ""),
                    "url": r.get("url", ""),
                    "snippet": r.get("description", ""),
                    "published_date": "",
                    "score": r.get("score", 0),
                }
                for r in web_results
            ],
            "total_results": len(web_results),
        }


class WebScrapingProvider(SearchProvider):
    """Web scraping fallback provider."""

    def __init__(self):
        super().__init__("web_scraping")

    def search(self, query: str, **kwargs) -> SearchResult:
        """Search using web scraping as last resort."""
        try:
            # Use web_fetch tool capability through requests + beautifulsoup
            import urllib.parse

            # Search via DuckDuckGo HTML (no API key needed)
            search_url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(query)}"

            import requests
            from bs4 import BeautifulSoup

            headers = {
                "User-Agent": "Mozilla/5.0 (compatible; OpenClawBot/1.0)"
            }

            response = requests.get(search_url, headers=headers, timeout=30)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            results = []

            for result in soup.select(".result")[:kwargs.get("max_results", 5)]:
                title_elem = result.select_one(".result__a")
                snippet_elem = result.select_one(".result__snippet")

                if title_elem:
                    results.append({
                        "title": title_elem.get_text(strip=True),
                        "url": title_elem.get("href", ""),
                        "snippet": snippet_elem.get_text(strip=True) if snippet_elem else "",
                        "published_date": "",
                        "score": 0,
                    })

            if not results:
                return SearchResult(
                    success=False,
                    provider="web_scraping",
                    query=query,
                    data={},
                    error="No results found via web scraping"
                )

            return SearchResult(
                success=True,
                provider="web_scraping",
                query=query,
                data={
                    "query": query,
                    "provider": "web_scraping",
                    "success": True,
                    "answer": "",
                    "results": results,
                    "total_results": len(results),
                    "note": "Results from web scraping (no API key required)"
                }
            )

        except Exception as e:
            return SearchResult(
                success=False,
                provider="web_scraping",
                query=query,
                data={},
                error=f"Web scraping failed: {str(e)}"
            )


class FallbackManager:
    """Manages the fallback chain for search providers."""

    def __init__(
        self,
        tavily_key: str | None = None,
        brave_key: str | None = None,
    ):
        """Initialize the fallback chain."""
        # Build chain: Tavily → Brave → Web Scraping
        self.tavily = TavilyProvider(api_key=tavily_key)
        self.brave = BraveProvider(api_key=brave_key)
        self.scraper = WebScrapingProvider()

        # Link the chain
        self.tavily.set_next(self.brave)
        self.brave.set_next(self.scraper)

        self.primary = self.tavily

    def search(self, query: str, **kwargs) -> dict[str, Any]:
        """
        Search with automatic fallback.

        Returns standardized result with metadata about which provider was used.
        """
        result = self.primary.search(query, **kwargs)

        return {
            "success": result.success,
            "provider_used": result.provider,
            "query": result.query,
            "data": result.data,
            "error": result.error,
        }

    def get_chain_info(self) -> dict[str, bool]:
        """Get availability info for each provider in chain."""
        tavily = TavilyProvider(self.tavily._api_key)
        brave = BraveProvider(self.brave._api_key)

        return {
            "tavily": tavily._init_tavily().is_available if tavily._init_tavily() else False,
            "brave": brave._is_available(),
            "web_scraping": True,  # Always available
        }
