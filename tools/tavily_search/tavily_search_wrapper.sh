#!/bin/bash
# Tavily Search Tool Wrapper Script
# Uses uv for dependency management

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="$SCRIPT_DIR/tavily_search.py"

# Check if uv is available
if ! command -v uv &> /dev/null; then
    echo "Error: uv is not installed." >&2
    echo "Install uv from https://github.com/astral-sh/uv" >&2
    exit 1
fi

# Run the Python script with tavily dependency
# Using --with to temporarily install tavily-python
exec uv run --with tavily-python "$PYTHON_SCRIPT" "$@"
