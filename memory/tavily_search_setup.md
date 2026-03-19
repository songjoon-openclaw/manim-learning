# Tavily Search Tool Setup Guide

A web search tool for OpenClaw integration using the Tavily API.

## Overview

This tool provides web search capabilities with support for:
- Basic and advanced search depths
- News filtering (time-based)
- Custom result limits
- JSON or markdown output formats
- Domain filtering (include/exclude)

## Installation

The tool uses `uv` for dependency management. No manual installation required - dependencies are handled automatically.

**Prerequisites:**
- `uv` installed (https://github.com/astral-sh/uv)

## Configuration

API key is stored in `tools/tavily_search/config.json`:

```json
{
  "api_key": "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",
  "default_max_results": 5,
  "default_search_depth": "basic"
}
```

Alternatively, set the `TAVILY_API_KEY` environment variable.

## Usage

### Basic Search

```bash
./tools/tavily_search/tavily_search_wrapper.sh "OpenAI GPT-5 news"
```

### Advanced Search

More comprehensive results with deeper crawling:

```bash
./tools/tavily_search/tavily_search_wrapper.sh --advanced "machine learning trends 2026"
```

### News Search

Search only news articles from the last 7 days:

```bash
./tools/tavily_search/tavily_search_wrapper.sh --news "AI breakthrough"
```

### Custom Result Count

Get up to 20 results (default is 5):

```bash
./tools/tavily_search/tavily_search_wrapper.sh --max-results 10 "quantum computing"
```

### JSON Output

Get results as JSON for programmatic use:

```bash
./tools/tavily_search/tavily_search_wrapper.sh --json "Python asyncio"
```

### Time Range Filter

Filter by time period:

```bash
./tools/tavily_search/tavily_search_wrapper.sh --time-range month "climate change"
```

Options: `day`, `week`, `month`, `year`

### Domain Filtering

Include only specific domains:

```bash
./tools/tavily_search/tavily_search_wrapper.sh \
  --include-domains "github.com,stackoverflow.com" \
  "Python tutorial"
```

Exclude specific domains:

```bash
./tools/tavily_search/tavily_search_wrapper.sh \
  --exclude-domains "pinterest.com" \
  "recipe ideas"
```

## Command Reference

| Option | Description | Default |
|--------|-------------|---------|
| `query` | Search query (required) | - |
| `--advanced` | Use advanced search depth | `basic` |
| `--news` | Search news only (last 7 days) | `false` |
| `--max-results N` | Number of results (1-20) | `5` |
| `--json` | Output as JSON | `false` (markdown) |
| `--time-range` | Filter by time (`day/week/month/year`) | None |
| `--include-domains` | Comma-separated domain whitelist | None |
| `--exclude-domains` | Comma-separated domain blacklist | None |

## Output Format

### Default (Markdown)

```markdown
# Search Results: Python asyncio

## AI Summary

Python asyncio is a library for writing concurrent code...

## 5 Results

### 1. Asyncio - Python Documentation
**URL:** https://docs.python.org/3/library/asyncio.html
**Published:** 2024-01-15
**Relevance:** 0.95

Asyncio is a Python library for writing concurrent code...

### 2. Python Asyncio Tutorial
...
```

### JSON Output

```json
{
  "query": "Python asyncio",
  "answer": "Python asyncio is...",
  "results": [
    {
      "title": "Asyncio - Python Documentation",
      "url": "https://docs.python.org/3/library/asyncio.html",
      "content": "Asyncio is a Python library...",
      "published_date": "2024-01-15",
      "score": 0.95
    }
  ]
}
```

## Files

| File | Description |
|------|-------------|
| `tavily_search.py` | Main Python module |
| `tavily_search_wrapper.sh` | Bash wrapper using uv |
| `config.json` | API key and default settings |

## Troubleshooting

### "uv is not installed"

Install uv:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### "tavily package not installed"

The wrapper handles this automatically. If running Python directly:
```bash
uv add tavily-python
```

### "Tavily API key required"

Ensure `config.json` exists with valid API key, or set:
```bash
export TAVILY_API_KEY="your-key-here"
```

## API Limits

Tavily free tier includes:
- 1,000 API calls/month
- Basic search depth
- Up to 5 results per query

For higher limits, upgrade at [tavily.com](https://tavily.com)

## Integration with OpenClaw

This tool can be called from OpenClaw agents:

```python
# Example OpenClaw integration
import subprocess

result = subprocess.run(
    ["./tools/tavily_search/tavily_search_wrapper.sh", "--json", "query"],
    capture_output=True,
    text=True
)
data = json.loads(result.stdout)
```
