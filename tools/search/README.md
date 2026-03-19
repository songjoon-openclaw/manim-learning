# Search Router with Fallback Chain

A unified search API that automatically falls back through multiple providers.

## Provider Chain

1. **Tavily Search API** (Primary) - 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
2. **Brave Search API** (Fallback) - Requires BRAVE_API_KEY environment variable
3. **Web Scraping** (Tertiary) - Always available, no API key needed

## Files

- `search_router.py` - Main entry point and CLI
- `tavily_search.py` - Tavily search implementation
- `fallback_manager.py` - Fallback chain management
- `search_wrapper.sh` - Wrapper script using uv for dependencies

## Usage

### Python API

```python
from tools.search.search_router import SearchRouter

router = SearchRouter()

# Simple search with automatic fallback
result = router.search("Python programming")
print(result["provider_used"])  # Shows which provider succeeded

# With options
result = router.search(
    query="machine learning",
    max_results=10,
    time_range="week",  # day, week, month, year
    include_answer=True
)
```

### CLI Usage

```bash
# Using wrapper (recommended)
./search_wrapper.sh "Python programming"

# Direct Python (requires dependencies)
python3 search_router.py "Python programming"

# With options
./search_wrapper.sh --advanced --max-results 10 "machine learning"
./search_wrapper.sh --time-range week --json "AI news"

# Health check
./search_wrapper.sh --health-check
```

## Configuration

### Tavily API Key
Already configured in `tools/tavily_search/config.json`:
- Key: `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`

### Brave API Key
Set via environment variable:
```bash
export BRAVE_API_KEY="your-brave-api-key"
```

## Response Format

```json
{
  "success": true,
  "provider_used": "tavily",
  "query": "Python programming",
  "data": {
    "answer": "AI-generated summary",
    "results": [
      {
        "title": "Result Title",
        "url": "https://...",
        "snippet": "Content snippet...",
        "published_date": "2024-01-15",
        "score": 0.95
      }
    ],
    "total_results": 5
  },
  "error": null
}
```

## Fallback Behavior

1. Attempts Tavily first
2. If Tavily fails or unavailable → tries Brave
3. If Brave fails or unavailable → uses web scraping
4. Returns error only if all providers fail
