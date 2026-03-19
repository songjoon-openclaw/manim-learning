#!/usr/bin/env python3
"""
Tavily Web Search - Primary Search Provider
Provides web search using Tavily API as the primary search source.
"""

import json
import os
from typing import Any

try:
    from tavily import TavilyClient
except ImportError:
    TavilyClient = None


class TavilySearch:
    """Tavily search implementation with error handling."""

    def __init__(self, api_key: str | None = None):
        """Initialize with API key from config or environment."""
        self.api_key = api_key or self._load_api_key()
        self.client = None
        self._available = False

        if self.api_key and TavilyClient:
            try:
                self.client = TavilyClient(api_key=self.api_key)
                self._available = True
            except Exception:
                self._available = False

    def _load_api_key(self) -> str | None:
        """Load API key from config file or environment."""
        # Check environment first
        if key := os.environ.get("TAVILY_API_KEY"):
            return key

        # Check config file - local and parent directories
        config_paths = [
            os.path.join(os.path.dirname(__file__), "config.json"),
            os.path.join(os.path.dirname(__file__), "..", "tavily_search", "config.json"),
            "/home/node/.openclaw/workspace/tools/tavily_search/config.json",
        ]

        for config_path in config_paths:
            config_path = os.path.abspath(config_path)
            if os.path.exists(config_path):
                try:
                    with open(config_path) as f:
                        config = json.load(f)
                        if key := config.get("api_key"):
                            return key
                except (json.JSONDecodeError, IOError):
                    continue

        return None

    @property
    def is_available(self) -> bool:
        """Check if Tavily search is available and configured."""
        return self._available and self.client is not None

    def search(
        self,
        query: str,
        max_results: int = 5,
        search_depth: str = "basic",
        time_range: str | None = None,
        include_answer: bool = True,
        **kwargs
    ) -> dict[str, Any]:
        """
        Perform a search with Tavily API.

        Args:
            query: Search query string
            max_results: Number of results (1-20)
            search_depth: 'basic' or 'advanced'
            time_range: Time filter ('day', 'week', 'month', 'year')
            include_answer: Include AI-generated answer

        Returns:
            Search results dictionary with standardized format
        """
        if not self.is_available:
            raise RuntimeError("Tavily search not available. Check API key and tavily package.")

        params = {
            "query": query,
            "search_depth": search_depth,
            "max_results": max(max_results, 1),
            "include_answer": include_answer,
            "include_raw_content": False,
        }

        if time_range:
            params["time_range"] = time_range

        # Add optional filters
        if include_domains := kwargs.get("include_domains"):
            params["include_domains"] = include_domains
        if exclude_domains := kwargs.get("exclude_domains"):
            params["exclude_domains"] = exclude_domains
        if topic := kwargs.get("topic"):
            params["topic"] = topic

        response = self.client.search(**params)

        # Standardize response format
        return self._standardize_response(response, query)

    def _standardize_response(self, response: dict, query: str) -> dict[str, Any]:
        """Standardize Tavily response to common format."""
        return {
            "query": query,
            "provider": "tavily",
            "success": True,
            "answer": response.get("answer", ""),
            "results": [
                {
                    "title": r.get("title", ""),
                    "url": r.get("url", ""),
                    "snippet": r.get("content", ""),
                    "published_date": r.get("published_date", ""),
                    "score": r.get("score", 0),
                }
                for r in response.get("results", [])
            ],
            "total_results": len(response.get("results", [])),
        }
