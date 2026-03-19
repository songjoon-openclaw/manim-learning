#!/usr/bin/env python3
"""
Tavily Web Search Tool for OpenClaw Integration
Provides web search capabilities with various filtering options.
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta
from typing import Any

# Try to import tavily, provide helpful error if not installed
try:
    from tavily import TavilyClient
except ImportError:
    print("Error: tavily package not installed.", file=sys.stderr)
    print("Install with: uv add tavily-python", file=sys.stderr)
    sys.exit(1)


class TavilySearchTool:
    """Tavily search tool with support for various search modes."""

    def __init__(self, api_key: str | None = None):
        """Initialize with API key from config or environment."""
        self.api_key = api_key or self._load_api_key()
        if not self.api_key:
            raise ValueError(
                "Tavily API key required. Set TAVILY_API_KEY environment variable "
                "or provide in config.json"
            )
        self.client = TavilyClient(api_key=self.api_key)

    def _load_api_key(self) -> str | None:
        """Load API key from config file or environment."""
        # Check environment first
        if key := os.environ.get("TAVILY_API_KEY"):
            return key

        # Check config file
        config_path = os.path.join(os.path.dirname(__file__), "config.json")
        if os.path.exists(config_path):
            try:
                with open(config_path) as f:
                    config = json.load(f)
                    return config.get("api_key")
            except (json.JSONDecodeError, IOError):
                pass

        return None

    def search(
        self,
        query: str,
        search_depth: str = "basic",
        max_results: int = 5,
        include_domains: list[str] | None = None,
        exclude_domains: list[str] | None = None,
        time_range: str | None = None,
        topic: str | None = None,
        include_answer: bool = True,
    ) -> dict[str, Any]:
        """
        Perform a search with Tavily API.

        Args:
            query: Search query string
            search_depth: 'basic' or 'advanced'
            max_results: Number of results (1-20)
            include_domains: List of domains to include
            exclude_domains: List of domains to exclude
            time_range: Time filter ('day', 'week', 'month', 'year')
            topic: Topic filter ('news', 'general', etc.)
            include_answer: Include AI-generated answer

        Returns:
            Search results dictionary
        """
        params = {
            "query": query,
            "search_depth": search_depth,
            "max_results": max(max_results, 1),
            "include_answer": include_answer,
            "include_raw_content": False,
        }

        if include_domains:
            params["include_domains"] = include_domains
        if exclude_domains:
            params["exclude_domains"] = exclude_domains
        if time_range:
            params["time_range"] = time_range
        if topic:
            params["topic"] = topic

        try:
            return self.client.search(**params)
        except Exception as e:
            return {"error": str(e), "query": query}

    def format_markdown(self, results: dict[str, Any]) -> str:
        """Format results as human-readable markdown."""
        if "error" in results:
            return f"## Search Error\n\n{results['error']}"

        output = []
        query = results.get("query", "Unknown query")
        answer = results.get("answer", "")

        output.append(f"# Search Results: {query}\n")

        if answer:
            output.append(f"## AI Summary\n\n{answer}\n")

        results_list = results.get("results", [])
        if not results_list:
            output.append("*No results found.*")
            return "\n".join(output)

        output.append(f"## {len(results_list)} Results\n")

        for i, result in enumerate(results_list, 1):
            title = result.get("title", "No title")
            url = result.get("url", "")
            content = result.get("content", "No snippet available")
            published = result.get("published_date", "")
            score = result.get("score", 0)

            output.append(f"### {i}. {title}")
            output.append(f"**URL:** {url}")

            if published:
                output.append(f"**Published:** {published}")

            if score:
                output.append(f"**Relevance:** {score:.2f}")

            output.append(f"\n{content}\n")

        return "\n".join(output)

    def format_json(self, results: dict[str, Any]) -> str:
        """Format results as JSON string."""
        return json.dumps(results, indent=2, ensure_ascii=False)


def main():
    """Main entry point for CLI usage."""
    parser = argparse.ArgumentParser(
        description="Tavily Web Search Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "Python programming"
  %(prog)s --advanced "machine learning"
  %(prog)s --news "AI breakthrough"
  %(prog)s --max-results 10 "quantum computing"
  %(prog)s --json "asyncio tutorial"
        """,
    )

    parser.add_argument("query", help="Search query string")
    parser.add_argument(
        "--advanced", action="store_true", help="Use advanced search depth"
    )
    parser.add_argument(
        "--news", action="store_true", help="Search news only (last 7 days)"
    )
    parser.add_argument(
        "--max-results", type=int, default=5, help="Maximum results (1-20, default: 5)"
    )
    parser.add_argument(
        "--json", action="store_true", help="Output as JSON instead of markdown"
    )
    parser.add_argument(
        "--time-range",
        choices=["day", "week", "month", "year"],
        help="Time filter for results",
    )
    parser.add_argument(
        "--include-domains",
        help="Comma-separated list of domains to include",
    )
    parser.add_argument(
        "--exclude-domains",
        help="Comma-separated list of domains to exclude",
    )

    args = parser.parse_args()

    # Determine search depth
    search_depth = "advanced" if args.advanced else "basic"

    # Determine topic and time range
    topic = "news" if args.news else None
    time_range = args.time_range or ("week" if args.news else None)

    # Parse domain filters
    include_domains = None
    if args.include_domains:
        include_domains = [d.strip() for d in args.include_domains.split(",")]

    exclude_domains = None
    if args.exclude_domains:
        exclude_domains = [d.strip() for d in args.exclude_domains.split(",")]

    try:
        tool = TavilySearchTool()
        results = tool.search(
            query=args.query,
            search_depth=search_depth,
            max_results=args.max_results,
            include_domains=include_domains,
            exclude_domains=exclude_domains,
            time_range=time_range,
            topic=topic,
        )

        if args.json:
            print(tool.format_json(results))
        else:
            print(tool.format_markdown(results))

    except ValueError as e:
        print(f"Configuration Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
