"""
Search Router Package

Provides unified search with fallback chain:
- Tavily (primary)
- Brave (fallback)
- Web scraping (tertiary)
"""

from .search_router import SearchRouter
from .fallback_manager import SearchResult, FallbackManager

__all__ = ["SearchRouter", "SearchResult", "FallbackManager"]
