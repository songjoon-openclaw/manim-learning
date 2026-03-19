#!/bin/bash
# Google Calendar wrapper — runs gcal.py with uv (handles deps automatically)
# Usage: gcal_wrapper.sh [list|calendars|create|delete] [args...]
#
# Examples:
#   gcal_wrapper.sh list --days 7
#   gcal_wrapper.sh list --query "meeting"
#   gcal_wrapper.sh calendars
#   gcal_wrapper.sh create "Team Meeting" "2026-03-19T14:00:00+09:00" "2026-03-19T15:00:00+09:00"
#   gcal_wrapper.sh delete EVENT_ID

SCRIPT_DIR="$(dirname "$0")"

uv run \
  --with google-auth \
  --with google-auth-oauthlib \
  --with google-auth-httplib2 \
  --with google-api-python-client \
  "$SCRIPT_DIR/gcal.py" "$@"
