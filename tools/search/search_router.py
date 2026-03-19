#!/usr/bin/env python3
"""
Search Router - Unified Search API with Fallback
Routes search requests through the fallback chain: Tavily → Brave → Web Scraping
"""

import argparse
import json
import sys
from typing import Any

# Try to import from local modules
try:
    from fallback_manager import FallbackManager, SearchResult
except ImportError:
    from .fallback_manager import FallbackManager, SearchResult


class SearchRouter:
    """
    Unified search router with automatic fallback handling.

    Primary: Tavily Search API
    Fallback: Brave Search API
    Tertiary: Direct web scraping
    """

    def __init__(self):
        """Initialize the search router with fallback chain."""
        self.manager = FallbackManager()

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
        Perform a search with automatic fallback.

        Args:
            query: Search query string
            max_results: Number of results (default: 5)
            search_depth: 'basic' or 'advanced' (only for Tavily)
            time_range: Time filter ('day', 'week', 'month', 'year')
            include_answer: Include AI-generated answer (Tavily only)

        Returns:
            Standardized search results with provider metadata
        """
        return self.manager.search(
            query=query,
            max_results=max_results,
            search_depth=search_depth,
            time_range=time_range,
            include_answer=include_answer,
            **kwargs
        )

    def format_markdown(self, result: dict[str, Any]) -> str:
        """Format search result as human-readable markdown."""
        if not result.get("success", False):
            error = result.get("error", "Unknown error")
            return f"## Search Error\n\n{error}"

        data = result.get("data", {})
        query = data.get("query", result.get("query", "Unknown"))
        provider = result.get("provider_used", "unknown")
        answer = data.get("answer", "")

        output = []
        output.append(f"# Search Results: {query}")
        output.append(f"**Provider:** `{provider}`\n")

        if note := data.get("note"):
            output.append(f"*{note}*\n")

        if answer:
            output.append(f"## AI Summary\n\n{answer}\n")

        results = data.get("results", [])
        total = data.get("total_results", len(results))

        output.append(f"## {total} Results\n")

        if not results:
            output.append("*No results found.*")
        else:
            for i, r in enumerate(results, 1):
                title = r.get("title", "No title")
                url = r.get("url", "")
                snippet = r.get("snippet", r.get("content", "No snippet available"))
                published = r.get("published_date", "")
                score = r.get("score", 0)

                output.append(f"### {i}. {title}")
                if url:
                    output.append(f"**URL:** {url}")
                if published:
                    output.append(f"**Published:** {published}")
                if score:
                    output.append(f"**Relevance:** {score:.2f}")
                output.append(f"\n{snippet}\n")

        return "\n".join(output)

    def format_json(self, result: dict[str, Any]) -> str:
        """Format search result as JSON string."""
        return json.dumps(result, indent=2, ensure_ascii=False)

    def health_check(self) -> dict[str, Any]:
        """Check health of all search providers."""
        chain_info = self.manager.get_chain_info()

        return {
            "status": "healthy" if any(chain_info.values()) else "degraded",
            "providers": chain_info,
            "chain_order": ["tavily", "brave", "web_scraping"],
        }


def main():
    """CLI entry point for the search router."""
    parser = argparse.ArgumentParser(
        description="Search Router - Unified Search API with Fallback Chain",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Provider Chain (in order):
  1. Tavily Search API (primary)
  2. Brave Search API (fallback)
  3. Web Scraping (last resort)

Examples:
  %(prog)s "Python programming"
  %(prog)s --advanced "machine learning"
  %(prog)s --max-results 10 "quantum computing"
  %(prog)s --time-range week "AI news"
  %(prog)s --json "asyncio tutorial"
  %(prog)s --health-check
        """,
    )

    parser.add_argument("query", nargs="?", help="Search query string")
    parser.add_argument(
        "--advanced", action="store_true", help="Use advanced search (Tavily only)"
    )
    parser.add_argument(
        "--max-results", type=int, default=5, help="Maximum results (default: 5)"
    )
    parser.add_argument(
        "--time-range",
        choices=["day", "week", "month", "year"],
        help="Time filter for results",
    )
    parser.add_argument(
        "--json", action="store_true", help="Output as JSON instead of markdown"
    )
    parser.add_argument(
        "--health-check", action="store_true", help="Check provider health status"
    )
    parser.add_argument(
        "--no-answer", action="store_true", help="Skip AI-generated answer"
    )

    args = parser.parse_args()

    router = SearchRouter()

    # Health check mode
    if args.health_check:
        health = router.health_check()
        print(json.dumps(health, indent=2))
        sys.exit(0)

    # Validate query
    if not args.query:
        parser.error("query is required (unless using --health-check)")

    # Determine search depth
    search_depth = "advanced" if args.advanced else "basic"

    try:
        result = router.search(
            query=args.query,
            max_results=args.max_results,
            search_depth=search_depth,
            time_range=args.time_range,
            include_answer=not args.no_answer,
        )

        if args.json:
            print(router.format_json(result))
        else:
            print(router.format_markdown(result))

        # Exit with error code if search failed
        if not result.get("success", False):
            sys.exit(1)

    except KeyboardInterrupt:
        print("\nSearch cancelled.", file=sys.stderr)
        sys.exit(130)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
