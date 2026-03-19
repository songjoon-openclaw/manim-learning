#!/bin/bash
# Search Router Wrapper Script
# Uses uv for dependency management

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_SCRIPT="$SCRIPT_DIR/search_router.py"

# Check if uv is available
if ! command -v uv &> /dev/null; then
    # Try common install locations
    if [ -f "$HOME/.local/bin/uv" ]; then
        export PATH="$HOME/.local/bin:$PATH"
    elif [ -f "/usr/local/bin/uv" ]; then
        export PATH="/usr/local/bin:$PATH"
    else
        echo "Error: uv is not installed." >&2
        echo "Install uv from https://github.com/astral-sh/uv" >&2
        exit 1
    fi
fi

# Run the Python script with required dependencies
# Using --with to temporarily install packages
exec uv run --with tavily-python --with beautifulsoup4 --with requests "$PYTHON_SCRIPT" "$@"
