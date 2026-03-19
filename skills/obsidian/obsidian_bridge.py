#!/usr/bin/env python3
"""
Obsidian Bridge for OpenClaw
============================
Provides file-based and REST API integration with Obsidian vaults.
Supports both direct file access and Obsidian Local REST API plugin.

Usage:
    python3 obsidian_bridge.py --help
    python3 obsidian_bridge.py list
    python3 obsidian_bridge.py read "Note Name"
    python3 obsidian_bridge.py write "Note Name" "Content here"
    python3 obsidian_bridge.py search "query"
    python3 obsidian_bridge.py create "Folder/Note" "Content"
    python3 obsidian_bridge.py append "Note Name" "Additional content"
"""

import os
import sys
import json
import glob
import argparse
import datetime
from pathlib import Path


# ─── Configuration ────────────────────────────────────────────────────────────

def find_vault():
    """Auto-detect Obsidian vault location."""
    # Check environment variable first
    env_vault = os.environ.get("OBSIDIAN_VAULT")
    if env_vault and Path(env_vault).exists():
        return Path(env_vault)

    # Check config file
    config_path = Path.home() / ".openclaw" / "workspace" / "skills" / "obsidian" / "config.json"
    if config_path.exists():
        try:
            config = json.loads(config_path.read_text())
            vault = Path(config.get("vault_path", ""))
            if vault.exists():
                return vault
        except Exception:
            pass

    # Common vault locations to search
    search_paths = [
        Path.home() / "Documents" / "Obsidian Vault",
        Path.home() / "Documents" / "obsidian",
        Path.home() / "Obsidian",
        Path.home() / "vault",
        Path.home() / "notes",
        Path.home() / "Notes",
    ]

    for p in search_paths:
        if p.exists() and (p / ".obsidian").exists():
            return p

    # Deep search (slower)
    for found in Path.home().rglob(".obsidian"):
        if found.is_dir():
            return found.parent

    return None


def load_config():
    config_path = Path.home() / ".openclaw" / "workspace" / "skills" / "obsidian" / "config.json"
    defaults = {
        "vault_path": str(Path.home() / "ObsidianVault"),
        "api_host": "http://localhost",
        "api_port": 27123,
        "api_token": "",
        "use_api": False,
        "default_folder": "",
        "date_format": "%Y-%m-%d",
        "daily_notes_folder": "Daily Notes",
        "daily_notes_format": "%Y-%m-%d",
    }
    if config_path.exists():
        try:
            saved = json.loads(config_path.read_text())
            defaults.update(saved)
        except Exception:
            pass
    return defaults


# ─── REST API Mode ────────────────────────────────────────────────────────────

def api_request(config, method, path, data=None):
    """Make request to Obsidian Local REST API."""
    try:
        import urllib.request
        import urllib.error
        url = f"{config['api_host']}:{config['api_port']}{path}"
        headers = {
            "Authorization": f"Bearer {config['api_token']}",
            "Content-Type": "application/json",
        }
        body = json.dumps(data).encode() if data else None
        req = urllib.request.Request(url, data=body, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=5) as resp:
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as e:
            return {"error": str(e), "status": e.code}
        except Exception as e:
            return {"error": str(e)}
    except Exception as e:
        return {"error": str(e)}


# ─── File-Based Mode ──────────────────────────────────────────────────────────

class ObsidianVault:
    """Direct file-based Obsidian vault access."""

    def __init__(self, vault_path):
        self.vault = Path(vault_path)
        if not self.vault.exists():
            self.vault.mkdir(parents=True, exist_ok=True)
            (self.vault / ".obsidian").mkdir(exist_ok=True)

    def resolve_note(self, name):
        """Resolve note name to Path. Handles relative paths and .md extension."""
        name = str(name).strip()
        if not name.endswith(".md"):
            name += ".md"
        return self.vault / name

    def list_notes(self, folder="", pattern="**/*.md"):
        """List all notes in vault (or subfolder)."""
        base = self.vault / folder if folder else self.vault
        notes = []
        for p in sorted(base.glob(pattern)):
            if ".obsidian" in p.parts:
                continue
            rel = p.relative_to(self.vault)
            notes.append({
                "path": str(rel),
                "name": p.stem,
                "modified": datetime.datetime.fromtimestamp(p.stat().st_mtime).isoformat(),
                "size": p.stat().st_size,
            })
        return notes

    def read_note(self, name):
        """Read a note's content."""
        path = self.resolve_note(name)
        if not path.exists():
            # Try fuzzy match
            matches = list(self.vault.glob(f"**/{Path(name).stem}.md"))
            matches = [m for m in matches if ".obsidian" not in m.parts]
            if matches:
                path = matches[0]
            else:
                return None
        return {
            "path": str(path.relative_to(self.vault)),
            "name": path.stem,
            "content": path.read_text(encoding="utf-8"),
            "modified": datetime.datetime.fromtimestamp(path.stat().st_mtime).isoformat(),
        }

    def write_note(self, name, content, overwrite=True):
        """Write/create a note."""
        path = self.resolve_note(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not overwrite:
            return {"error": f"Note already exists: {name}", "path": str(path)}
        path.write_text(content, encoding="utf-8")
        return {
            "path": str(path.relative_to(self.vault)),
            "name": path.stem,
            "status": "created" if not path.exists() else "updated",
            "size": path.stat().st_size,
        }

    def append_note(self, name, content, separator="\n\n"):
        """Append content to an existing note."""
        path = self.resolve_note(name)
        if not path.exists():
            return self.write_note(name, content)
        existing = path.read_text(encoding="utf-8")
        path.write_text(existing.rstrip() + separator + content, encoding="utf-8")
        return {
            "path": str(path.relative_to(self.vault)),
            "name": path.stem,
            "status": "appended",
            "size": path.stat().st_size,
        }

    def delete_note(self, name):
        """Delete a note."""
        path = self.resolve_note(name)
        if not path.exists():
            return {"error": f"Note not found: {name}"}
        path.unlink()
        return {"status": "deleted", "path": str(name)}

    def search_notes(self, query, case_sensitive=False):
        """Search note content for query string."""
        results = []
        q = query if case_sensitive else query.lower()
        for note_info in self.list_notes():
            path = self.vault / note_info["path"]
            try:
                content = path.read_text(encoding="utf-8")
                check = content if case_sensitive else content.lower()
                if q in check:
                    # Find matching lines
                    lines = content.split("\n")
                    matches = [
                        {"line": i + 1, "text": line.strip()}
                        for i, line in enumerate(lines)
                        if q in (line if case_sensitive else line.lower())
                    ]
                    results.append({
                        "path": note_info["path"],
                        "name": note_info["name"],
                        "matches": matches[:5],  # limit to 5 matches per file
                        "match_count": len(matches),
                    })
            except Exception:
                pass
        return results

    def get_daily_note(self, config, date=None):
        """Get or create today's daily note."""
        if date is None:
            date = datetime.date.today()
        folder = config.get("daily_notes_folder", "Daily Notes")
        fmt = config.get("daily_notes_format", "%Y-%m-%d")
        name = f"{folder}/{date.strftime(fmt)}"
        return name

    def create_daily_note(self, config, content="", date=None):
        """Create or get daily note."""
        if date is None:
            date = datetime.date.today()
        name = self.get_daily_note(config, date)
        existing = self.read_note(name)
        if existing:
            if content:
                return self.append_note(name, content)
            return existing
        # Create with template
        template = f"# {date.strftime('%Y-%m-%d')}\n\n{content}" if content else f"# {date.strftime('%Y-%m-%d')}\n\n"
        return self.write_note(name, template)


# ─── CLI Interface ─────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Obsidian Bridge for OpenClaw")
    subparsers = parser.add_subparsers(dest="command", help="Command")

    # config
    p_config = subparsers.add_parser("config", help="Show or set configuration")
    p_config.add_argument("--set-vault", help="Set vault path")
    p_config.add_argument("--set-api-token", help="Set Local REST API token")
    p_config.add_argument("--set-api-port", type=int, help="Set API port (default: 27123)")

    # status
    subparsers.add_parser("status", help="Show vault status")

    # list
    p_list = subparsers.add_parser("list", help="List notes")
    p_list.add_argument("folder", nargs="?", default="", help="Subfolder to list")

    # read
    p_read = subparsers.add_parser("read", help="Read a note")
    p_read.add_argument("name", help="Note name or path")

    # write
    p_write = subparsers.add_parser("write", help="Write/create a note")
    p_write.add_argument("name", help="Note name or path")
    p_write.add_argument("content", nargs="?", default="", help="Content (or pass via stdin)")
    p_write.add_argument("--no-overwrite", action="store_true", help="Fail if note exists")

    # append
    p_append = subparsers.add_parser("append", help="Append to a note")
    p_append.add_argument("name", help="Note name or path")
    p_append.add_argument("content", nargs="?", default="", help="Content to append")

    # delete
    p_delete = subparsers.add_parser("delete", help="Delete a note")
    p_delete.add_argument("name", help="Note name or path")

    # search
    p_search = subparsers.add_parser("search", help="Search notes")
    p_search.add_argument("query", help="Search query")
    p_search.add_argument("--case-sensitive", action="store_true")

    # daily
    p_daily = subparsers.add_parser("daily", help="Create/get/append today's daily note")
    p_daily.add_argument("content", nargs="?", default="", help="Content to add")

    args = parser.parse_args()

    config = load_config()

    if args.command == "config":
        updated = False
        if args.set_vault:
            config["vault_path"] = args.set_vault
            updated = True
        if args.set_api_token:
            config["api_token"] = args.set_api_token
            config["use_api"] = True
            updated = True
        if args.set_api_port:
            config["api_port"] = args.set_api_port
            updated = True
        if updated:
            config_path = Path.home() / ".openclaw" / "workspace" / "skills" / "obsidian" / "config.json"
            config_path.write_text(json.dumps(config, indent=2))
            print(json.dumps({"status": "saved", "config": config}, indent=2))
        else:
            print(json.dumps(config, indent=2))
        return

    # Resolve vault
    vault_path = find_vault() or Path(config["vault_path"])
    vault = ObsidianVault(vault_path)

    if args.command == "status" or args.command is None:
        notes = vault.list_notes()
        print(json.dumps({
            "vault_path": str(vault_path),
            "vault_exists": vault_path.exists(),
            "obsidian_config_exists": (vault_path / ".obsidian").exists(),
            "total_notes": len(notes),
            "api_configured": bool(config.get("api_token")),
            "api_url": f"{config['api_host']}:{config['api_port']}",
        }, indent=2))

    elif args.command == "list":
        notes = vault.list_notes(args.folder)
        print(json.dumps(notes, indent=2))

    elif args.command == "read":
        result = vault.read_note(args.name)
        if result is None:
            print(json.dumps({"error": f"Note not found: {args.name}"}))
            sys.exit(1)
        print(json.dumps(result, indent=2))

    elif args.command == "write":
        content = args.content
        if not content and not sys.stdin.isatty():
            content = sys.stdin.read()
        result = vault.write_note(args.name, content, overwrite=not args.no_overwrite)
        print(json.dumps(result, indent=2))

    elif args.command == "append":
        content = args.content
        if not content and not sys.stdin.isatty():
            content = sys.stdin.read()
        result = vault.append_note(args.name, content)
        print(json.dumps(result, indent=2))

    elif args.command == "delete":
        result = vault.delete_note(args.name)
        print(json.dumps(result, indent=2))

    elif args.command == "search":
        results = vault.search_notes(args.query, args.case_sensitive)
        print(json.dumps(results, indent=2))

    elif args.command == "daily":
        content = args.content
        if not content and not sys.stdin.isatty():
            content = sys.stdin.read()
        result = vault.create_daily_note(config, content)
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
