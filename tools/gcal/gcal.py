#!/usr/bin/env python3
"""
Google Calendar Integration for OpenClaw
=========================================
Uses Google Calendar API v3 with OAuth2.
Requires: google-auth, google-auth-oauthlib, google-auth-httplib2, google-api-python-client

Authentication:
  1. First run: triggers OAuth2 browser flow, saves token to ~/.openclaw/credentials/gcal_token.json
  2. Subsequent runs: uses saved token (auto-refreshes if expired)
  
Setup:
  1. Go to Google Cloud Console -> APIs & Services -> Credentials
  2. Create OAuth 2.0 Client ID (Desktop App)
  3. Download as client_secret.json -> save to ~/.openclaw/credentials/gcal_client_secret.json
  4. Enable Google Calendar API in the project
"""

import os
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

# Paths
CREDS_DIR = Path.home() / ".openclaw" / "credentials"
TOKEN_FILE = CREDS_DIR / "gcal_token.json"
CLIENT_SECRET_FILE = CREDS_DIR / "gcal_client_secret.json"
SCOPES = ["https://www.googleapis.com/auth/calendar"]


def get_credentials():
    """Get or refresh OAuth2 credentials."""
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request

    creds = None

    # Load saved token if it exists
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    # Refresh or get new credentials
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CLIENT_SECRET_FILE.exists():
                print(f"ERROR: Client secret not found at {CLIENT_SECRET_FILE}")
                print("Please download OAuth2 client secret from Google Cloud Console")
                print("and save it to:", CLIENT_SECRET_FILE)
                sys.exit(1)
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CLIENT_SECRET_FILE), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token for future use
        CREDS_DIR.mkdir(parents=True, exist_ok=True)
        TOKEN_FILE.write_text(creds.to_json())
        print(f"Token saved to {TOKEN_FILE}")

    return creds


def get_service():
    """Build and return the Google Calendar service."""
    from googleapiclient.discovery import build
    creds = get_credentials()
    return build("calendar", "v3", credentials=creds)


def list_events(calendar_id="primary", max_results=10, days_ahead=7, query=None):
    """
    List upcoming events from a calendar.
    
    Args:
        calendar_id: Calendar ID (default: 'primary')
        max_results: Max number of events to return
        days_ahead: How many days ahead to look
        query: Free-text search query
    
    Returns:
        List of event dicts
    """
    from datetime import timedelta
    service = get_service()
    
    now = datetime.now(timezone.utc)
    time_max = now + timedelta(days=days_ahead)
    
    params = {
        "calendarId": calendar_id,
        "timeMin": now.isoformat(),
        "timeMax": time_max.isoformat(),
        "maxResults": max_results,
        "singleEvents": True,
        "orderBy": "startTime",
    }
    if query:
        params["q"] = query
    
    events_result = service.events().list(**params).execute()
    events = events_result.get("items", [])
    return events


def create_event(summary, start_dt, end_dt, description=None, location=None,
                 attendees=None, calendar_id="primary"):
    """
    Create a new calendar event.
    
    Args:
        summary: Event title
        start_dt: Start datetime (datetime object or ISO string)
        end_dt: End datetime (datetime object or ISO string)
        description: Optional description
        location: Optional location
        attendees: Optional list of email strings
        calendar_id: Calendar to add event to
    
    Returns:
        Created event dict
    """
    service = get_service()
    
    # Convert datetime objects to ISO strings if needed
    if isinstance(start_dt, datetime):
        start_str = start_dt.isoformat()
    else:
        start_str = start_dt
    
    if isinstance(end_dt, datetime):
        end_str = end_dt.isoformat()
    else:
        end_str = end_dt
    
    event = {
        "summary": summary,
        "start": {"dateTime": start_str, "timeZone": "Asia/Seoul"},
        "end": {"dateTime": end_str, "timeZone": "Asia/Seoul"},
    }
    
    if description:
        event["description"] = description
    if location:
        event["location"] = location
    if attendees:
        event["attendees"] = [{"email": email} for email in attendees]
    
    result = service.events().insert(calendarId=calendar_id, body=event).execute()
    return result


def update_event(event_id, calendar_id="primary", **kwargs):
    """
    Update an existing event.
    
    Args:
        event_id: The event ID to update
        calendar_id: Calendar containing the event
        **kwargs: Fields to update (summary, description, location, etc.)
    
    Returns:
        Updated event dict
    """
    service = get_service()
    
    # Get existing event
    event = service.events().get(calendarId=calendar_id, eventId=event_id).execute()
    
    # Apply updates
    for key, value in kwargs.items():
        if key == "start_dt":
            if isinstance(value, datetime):
                event["start"]["dateTime"] = value.isoformat()
            else:
                event["start"]["dateTime"] = value
        elif key == "end_dt":
            if isinstance(value, datetime):
                event["end"]["dateTime"] = value.isoformat()
            else:
                event["end"]["dateTime"] = value
        else:
            event[key] = value
    
    result = service.events().update(
        calendarId=calendar_id, eventId=event_id, body=event
    ).execute()
    return result


def delete_event(event_id, calendar_id="primary"):
    """
    Delete a calendar event.
    
    Args:
        event_id: The event ID to delete
        calendar_id: Calendar containing the event
    """
    service = get_service()
    service.events().delete(calendarId=calendar_id, eventId=event_id).execute()
    return True


def list_calendars():
    """List all calendars accessible to the user."""
    service = get_service()
    calendar_list = service.calendarList().list().execute()
    return calendar_list.get("items", [])


def format_event(event):
    """Format an event dict for display."""
    start = event["start"].get("dateTime", event["start"].get("date"))
    end = event["end"].get("dateTime", event["end"].get("date"))
    summary = event.get("summary", "(No title)")
    location = event.get("location", "")
    desc = event.get("description", "")
    event_id = event.get("id", "")
    
    lines = [f"📅 {summary}"]
    lines.append(f"   Start: {start}")
    lines.append(f"   End:   {end}")
    if location:
        lines.append(f"   📍 {location}")
    if desc:
        lines.append(f"   📝 {desc[:100]}{'...' if len(desc) > 100 else ''}")
    lines.append(f"   ID: {event_id}")
    return "\n".join(lines)


# CLI interface
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Google Calendar CLI for OpenClaw")
    subparsers = parser.add_subparsers(dest="command")
    
    # list command
    list_p = subparsers.add_parser("list", help="List upcoming events")
    list_p.add_argument("--days", type=int, default=7, help="Days ahead to look")
    list_p.add_argument("--max", type=int, default=10, help="Max results")
    list_p.add_argument("--calendar", default="primary", help="Calendar ID")
    list_p.add_argument("--query", help="Search query")
    list_p.add_argument("--json", action="store_true", help="Output as JSON")
    
    # calendars command
    cals_p = subparsers.add_parser("calendars", help="List all calendars")
    
    # create command
    create_p = subparsers.add_parser("create", help="Create an event")
    create_p.add_argument("summary", help="Event title")
    create_p.add_argument("start", help="Start datetime (ISO format, e.g. 2026-03-18T10:00:00+09:00)")
    create_p.add_argument("end", help="End datetime (ISO format)")
    create_p.add_argument("--description", help="Event description")
    create_p.add_argument("--location", help="Event location")
    create_p.add_argument("--calendar", default="primary", help="Calendar ID")
    
    # delete command
    del_p = subparsers.add_parser("delete", help="Delete an event")
    del_p.add_argument("event_id", help="Event ID to delete")
    del_p.add_argument("--calendar", default="primary", help="Calendar ID")
    
    args = parser.parse_args()
    
    if args.command == "list":
        events = list_events(
            calendar_id=args.calendar,
            max_results=args.max,
            days_ahead=args.days,
            query=args.query
        )
        if args.json:
            print(json.dumps(events, indent=2, ensure_ascii=False))
        else:
            if not events:
                print("No events found.")
            else:
                print(f"Found {len(events)} events:\n")
                for event in events:
                    print(format_event(event))
                    print()
    
    elif args.command == "calendars":
        cals = list_calendars()
        for cal in cals:
            print(f"📆 {cal.get('summary', '?')} (ID: {cal['id']})")
    
    elif args.command == "create":
        event = create_event(
            summary=args.summary,
            start_dt=args.start,
            end_dt=args.end,
            description=args.description,
            location=args.location,
            calendar_id=args.calendar
        )
        print("✅ Event created!")
        print(format_event(event))
        print(f"Link: {event.get('htmlLink', '')}")
    
    elif args.command == "delete":
        delete_event(args.event_id, calendar_id=args.calendar)
        print(f"✅ Event {args.event_id} deleted.")
    
    else:
        parser.print_help()
