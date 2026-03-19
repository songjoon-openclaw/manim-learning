#!/bin/bash
# OneDrive wrapper — runs onedrive.py with uv (handles deps automatically)
# Usage: onedrive_wrapper.sh <command> [args...]
#
# First run: will prompt for Azure app registration + browser auth
# Subsequent runs: uses cached token (auto-refreshes)
#
# Examples:
#   onedrive_wrapper.sh whoami
#   onedrive_wrapper.sh list
#   onedrive_wrapper.sh list Documents
#   onedrive_wrapper.sh upload ~/file.pdf --dest Documents/
#   onedrive_wrapper.sh download Documents/file.pdf --out ./file.pdf
#   onedrive_wrapper.sh delete old_file.txt --force
#   onedrive_wrapper.sh mkdir Projects/2026
#   onedrive_wrapper.sh search "quarterly report"
#   onedrive_wrapper.sh share Documents/report.pdf --type edit
#   onedrive_wrapper.sh info Documents/
#   onedrive_wrapper.sh logout
#
# Setup:
#   1. Register Azure app: https://aka.ms/AppRegistrations
#   2. Set client ID: export ONEDRIVE_CLIENT_ID=<your-client-id>
#      or: echo '{"client_id": "YOUR_CLIENT_ID"}' > ~/.openclaw/credentials/onedrive_config.json
#   3. Run: onedrive_wrapper.sh whoami  (authenticates on first run)

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

uv run \
  --with msal \
  --with requests \
  "$SCRIPT_DIR/onedrive.py" "$@"
