---
name: tavily-search
description: Web search with Tavily API for accurate results and automatic summaries. Use when needing web search with structured output, source citations, or AI-generated summaries.
---

# Tavily Search

## Description

Web search using Tavily API with accurate results, automatic summarization, and structured output with source citations.

**Use when:**
- Searching the web with structured results
- Needing AI-generated summaries of search results
- Requiring source citations for information
- Doing research with multiple sources
- Needing filtered, high-quality results

**Don't use when:**
- Simple quick searches → Use web_search function
- Image searches → Use image search tools
- News-specific queries → Use news APIs
- Academic paper searches → Use Google Scholar

## Setup

```bash
cd tools/tavily_search
chmod +x tavily_search_wrapper.sh
```

**Requirements:**
- Tavily API key (set in config.json or TAVILY_API_KEY env var)
- Python 3.8+
- requests package

**Configuration:**
Edit `config.json` to set your API key:
```json
{
  "api_key": "tvly-dev-your-key-here"
}
```

## Usage

### Basic Search

```bash
./tavily_search_wrapper.sh "your search query"
```

### Search with Options

```bash
./tavily_search_wrapper.sh "query" --max-results 10 --include-answer
```

### Search Specific Domains

```bash
./tavily_search_wrapper.sh "query" --include-domains "github.com,stackoverflow.com"
```

### Raw JSON Output

```bash
./tavily_search_wrapper.sh "query" --raw
```

## Examples

### Example 1: Basic search

```bash
./tavily_search_wrapper.sh "Python async best practices"
```

**Output:**
```
🔍 Search: Python async best practices

📌 Answer:
Python async/await provides concurrent I/O operations. Best practices include:
- Use asyncio.run() as entry point
- Avoid blocking calls in async functions
- Use asyncio.gather() for parallel tasks

📚 Sources:
1. docs.python.org - asyncio documentation
2. realpython.com - Async IO in Python
3. stackoverflow.com - Common async patterns
```

### Example 2: Research with more results

```bash
./tavily_search_wrapper.sh "machine learning trends 2024" --max-results 15
```

**Output:**
```
🔍 Search: machine learning trends 2024

📌 Answer:
Key ML trends in 2024 include multimodal AI, smaller efficient models,
and agent-based systems for complex tasks.

📚 Sources (15 results):
1. arxiv.org - Survey of multimodal models
2. openai.com - GPT-4V capabilities
3. anthropic.com - Claude 3 technical report
...
```

### Example 3: Technical documentation search

```bash
./tavily_search_wrapper.sh "Docker compose volume syntax" --include-domains "docs.docker.com"
```

**Output:**
```
🔍 Search: Docker compose volume syntax

📌 Answer:
Docker Compose volumes use the syntax:
volumes:
  - host_path:container_path:mode

📚 Sources:
1. docs.docker.com - Compose file reference
```

## Notes

- Requires Tavily API key (free tier available)
- Rate limits apply based on your plan
- Results include titles, URLs, snippets, and optional AI summaries
- Can filter by domains, exclude domains, or search specific sites
- Supports search depth: basic or comprehensive
- API documentation: https://docs.tavily.com/

## Related

- web_search function - Built-in search (no API key needed)
- Tavily API docs: https://docs.tavily.com/
- Alternative: Brave Search API
- Python client: tavily-python package
