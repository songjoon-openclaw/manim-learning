#!/usr/bin/env python3
"""
Microsoft OneDrive Integration for OpenClaw
=============================================
Uses Microsoft Graph API v1.0 with OAuth2 (MSAL device code flow).
Requires: msal, requests

Authentication:
  1. First run: triggers OAuth2 device code flow (no browser required on headless)
  2. Subsequent runs: uses saved token (auto-refreshes if expired)

Setup:
  1. Go to https://portal.azure.com -> Azure Active Directory -> App registrations
  2. New registration: name it (e.g., "OpenClaw OneDrive"), select "Personal Microsoft accounts only"
     (or "Any Microsoft account" for both personal + business)
  3. Authentication -> Add a platform -> Mobile and desktop applications
     -> Check: https://login.microsoftonline.com/common/oauth2/nativeclient
  4. Copy the Application (client) ID -> set ONEDRIVE_CLIENT_ID below or in env
  5. No client secret needed (public client / device code flow)

Usage:
  onedrive.py list [--folder /path]
  onedrive.py upload <local_file> [--dest /remote/path/]
  onedrive.py download <remote_path> [--out local_file]
  onedrive.py delete <remote_path>
  onedrive.py mkdir <remote_path>
  onedrive.py search <query>
  onedrive.py share <remote_path> [--type view|edit]
  onedrive.py info <remote_path>
  onedrive.py logout
"""

import os
import sys
import json
import time
import argparse
import mimetypes
from pathlib import Path

try:
    import msal
    import requests
except ImportError:
    print("ERROR: Missing dependencies. Run with the wrapper script (onedrive_wrapper.sh)")
    sys.exit(1)

# ─── Config ──────────────────────────────────────────────────────────────────

CREDS_DIR = Path.home() / ".openclaw" / "credentials"
TOKEN_FILE = CREDS_DIR / "onedrive_token.json"
CONFIG_FILE = CREDS_DIR / "onedrive_config.json"

# Microsoft Graph API endpoint
GRAPH_BASE = "https://graph.microsoft.com/v1.0"

# OAuth2 scopes — Files.ReadWrite covers read + write on OneDrive
# offline_access ensures refresh token is returned
SCOPES = [
    "Files.ReadWrite",
    "Files.ReadWrite.All",
    "User.Read",
    "offline_access",
]

# Authority — "common" supports both personal and business/school accounts
AUTHORITY = "https://login.microsoftonline.com/common"


# ─── Config loading ──────────────────────────────────────────────────────────

def load_config() -> dict:
    """Load client config from file or environment."""
    client_id = os.environ.get("ONEDRIVE_CLIENT_ID")
    
    if CONFIG_FILE.exists():
        cfg = json.loads(CONFIG_FILE.read_text())
        client_id = client_id or cfg.get("client_id")
    
    if not client_id:
        print("ERROR: OneDrive client ID not configured.")
        print()
        print("Option 1 — Set environment variable:")
        print("  export ONEDRIVE_CLIENT_ID=<your-azure-app-client-id>")
        print()
        print("Option 2 — Create config file:")
        print(f"  mkdir -p {CREDS_DIR}")
        print(f'  echo \'{{"client_id": "<your-client-id>"}}\' > {CONFIG_FILE}')
        print()
        print("To get a client ID, register an app at: https://aka.ms/AppRegistrations")
        sys.exit(1)
    
    return {"client_id": client_id}


# ─── Authentication ───────────────────────────────────────────────────────────

def get_msal_app(client_id: str) -> msal.PublicClientApplication:
    """Create MSAL public client app with token cache."""
    cache = msal.SerializableTokenCache()
    
    if TOKEN_FILE.exists():
        cache.deserialize(TOKEN_FILE.read_text())
    
    app = msal.PublicClientApplication(
        client_id=client_id,
        authority=AUTHORITY,
        token_cache=cache,
    )
    return app, cache


def save_cache(cache: msal.SerializableTokenCache):
    """Persist token cache to disk securely."""
    if cache.has_state_changed:
        CREDS_DIR.mkdir(parents=True, exist_ok=True)
        TOKEN_FILE.write_text(cache.serialize())
        TOKEN_FILE.chmod(0o600)  # owner read/write only


def get_access_token(client_id: str) -> str:
    """Get a valid access token, refreshing or acquiring via device code if needed."""
    app, cache = get_msal_app(client_id)
    
    # Try silent acquire first (uses cached/refresh token)
    accounts = app.get_accounts()
    result = None
    if accounts:
        result = app.acquire_token_silent(SCOPES, account=accounts[0])
    
    if result and "access_token" in result:
        save_cache(cache)
        return result["access_token"]
    
    # Fall back to device code flow (works on headless/SSH environments)
    print("🔐 OneDrive authentication required...")
    flow = app.initiate_device_flow(scopes=SCOPES)
    
    if "user_code" not in flow:
        raise RuntimeError(f"Failed to initiate device flow: {flow.get('error_description')}")
    
    print()
    print("=" * 60)
    print(flow["message"])
    print("=" * 60)
    print()
    
    result = app.acquire_token_by_device_flow(flow)
    
    if "access_token" not in result:
        error = result.get("error", "unknown")
        desc = result.get("error_description", "")
        raise RuntimeError(f"Authentication failed: {error} — {desc}")
    
    save_cache(cache)
    print("✅ Authentication successful!")
    return result["access_token"]


# ─── API helpers ─────────────────────────────────────────────────────────────

def api_headers(token: str) -> dict:
    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }


def item_path_url(path: str) -> str:
    """Convert a OneDrive path to Graph API URL."""
    path = path.strip("/")
    if not path or path == "":
        return f"{GRAPH_BASE}/me/drive/root"
    return f"{GRAPH_BASE}/me/drive/root:/{path}"


def api_get(token: str, url: str, params: dict = None) -> dict:
    resp = requests.get(url, headers=api_headers(token), params=params)
    resp.raise_for_status()
    return resp.json()


def api_delete(token: str, url: str):
    resp = requests.delete(url, headers=api_headers(token))
    if resp.status_code not in (200, 204):
        resp.raise_for_status()


def api_post(token: str, url: str, data: dict) -> dict:
    resp = requests.post(url, headers={**api_headers(token), "Content-Type": "application/json"},
                        json=data)
    resp.raise_for_status()
    return resp.json()


def api_patch(token: str, url: str, data: dict) -> dict:
    resp = requests.patch(url, headers={**api_headers(token), "Content-Type": "application/json"},
                         json=data)
    resp.raise_for_status()
    return resp.json()


# ─── Core operations ─────────────────────────────────────────────────────────

def cmd_list(token: str, folder: str = "/", json_out: bool = False):
    """List files and folders at the given path."""
    if folder.strip("/") == "":
        url = f"{GRAPH_BASE}/me/drive/root/children"
    else:
        url = f"{GRAPH_BASE}/me/drive/root:/{folder.strip('/')}:/children"
    
    params = {"$select": "name,size,lastModifiedDateTime,folder,file,id", "$top": 200}
    data = api_get(token, url, params)
    items = data.get("value", [])
    
    if json_out:
        print(json.dumps(items, indent=2))
        return
    
    if not items:
        print(f"(empty folder: {folder})")
        return
    
    print(f"\n📁 {folder}")
    print("-" * 70)
    print(f"{'Name':<40} {'Type':<8} {'Size':>10}  Modified")
    print("-" * 70)
    
    for item in sorted(items, key=lambda x: (0 if "folder" in x else 1, x["name"].lower())):
        is_dir = "folder" in item
        icon = "📁" if is_dir else "📄"
        size = item.get("size", 0)
        size_str = _human_size(size) if not is_dir else ""
        modified = item.get("lastModifiedDateTime", "")[:10]
        name = item["name"]
        if is_dir:
            name += "/"
        print(f"{icon} {name:<38} {'DIR' if is_dir else 'file':<8} {size_str:>10}  {modified}")
    
    print(f"\nTotal: {len(items)} items")


def cmd_upload(token: str, local_path: str, dest: str = None, json_out: bool = False):
    """Upload a local file to OneDrive."""
    local = Path(local_path)
    if not local.exists():
        print(f"ERROR: Local file not found: {local_path}")
        sys.exit(1)
    
    filename = local.name
    if dest:
        dest = dest.strip("/")
        remote_path = f"{dest}/{filename}" if not dest.endswith(filename) else dest
    else:
        remote_path = filename
    
    file_size = local.stat().st_size
    
    # Simple upload for files < 4MB; use upload session for larger
    if file_size < 4 * 1024 * 1024:
        url = f"{GRAPH_BASE}/me/drive/root:/{remote_path}:/content"
        mime = mimetypes.guess_type(str(local))[0] or "application/octet-stream"
        
        print(f"⬆️  Uploading {local.name} ({_human_size(file_size)}) → /{remote_path}")
        
        with open(local, "rb") as f:
            resp = requests.put(url,
                headers={**api_headers(token), "Content-Type": mime},
                data=f)
        resp.raise_for_status()
        item = resp.json()
    else:
        # Resumable upload session for large files
        url = f"{GRAPH_BASE}/me/drive/root:/{remote_path}:/createUploadSession"
        session_data = api_post(token, url, {
            "item": {"@microsoft.graph.conflictBehavior": "replace"}
        })
        upload_url = session_data["uploadUrl"]
        
        print(f"⬆️  Uploading {local.name} ({_human_size(file_size)}) → /{remote_path} [resumable]")
        
        chunk_size = 10 * 1024 * 1024  # 10MB chunks
        uploaded = 0
        
        with open(local, "rb") as f:
            while True:
                chunk = f.read(chunk_size)
                if not chunk:
                    break
                end = uploaded + len(chunk) - 1
                headers = {
                    "Content-Length": str(len(chunk)),
                    "Content-Range": f"bytes {uploaded}-{end}/{file_size}",
                }
                resp = requests.put(upload_url, headers=headers, data=chunk)
                if resp.status_code in (200, 201):
                    item = resp.json()
                    break
                elif resp.status_code == 202:
                    uploaded += len(chunk)
                    pct = int(uploaded / file_size * 100)
                    print(f"  ... {pct}% ({_human_size(uploaded)}/{_human_size(file_size)})")
                else:
                    resp.raise_for_status()
    
    if json_out:
        print(json.dumps(item, indent=2))
    else:
        print(f"✅ Uploaded: {item['name']} (id: {item['id'][:16]}...)")
        print(f"   Web URL: {item.get('webUrl', 'N/A')}")


def cmd_download(token: str, remote_path: str, out: str = None, json_out: bool = False):
    """Download a file from OneDrive."""
    url = f"{GRAPH_BASE}/me/drive/root:/{remote_path.strip('/')}"
    item = api_get(token, url)
    
    if "folder" in item:
        print(f"ERROR: {remote_path} is a folder, not a file")
        sys.exit(1)
    
    download_url = item.get("@microsoft.graph.downloadUrl")
    if not download_url:
        print("ERROR: Could not get download URL (may require re-authentication)")
        sys.exit(1)
    
    local_path = Path(out) if out else Path(item["name"])
    file_size = item.get("size", 0)
    
    print(f"⬇️  Downloading {item['name']} ({_human_size(file_size)}) → {local_path}")
    
    with requests.get(download_url, stream=True) as r:
        r.raise_for_status()
        with open(local_path, "wb") as f:
            downloaded = 0
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
                downloaded += len(chunk)
    
    if json_out:
        print(json.dumps({"local_path": str(local_path), "size": file_size}, indent=2))
    else:
        print(f"✅ Downloaded: {local_path} ({_human_size(local_path.stat().st_size)})")


def cmd_delete(token: str, remote_path: str, force: bool = False):
    """Delete a file or folder from OneDrive."""
    url = f"{GRAPH_BASE}/me/drive/root:/{remote_path.strip('/')}"
    
    # Check existence first
    try:
        item = api_get(token, url)
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            print(f"ERROR: Not found: {remote_path}")
            sys.exit(1)
        raise
    
    is_dir = "folder" in item
    kind = "folder" if is_dir else "file"
    
    if not force:
        count = item.get("folder", {}).get("childCount", 0) if is_dir else 0
        confirm_str = f"Delete {kind}: {remote_path}"
        if is_dir and count > 0:
            confirm_str += f" ({count} items inside)"
        confirm_str += "? [y/N] "
        ans = input(confirm_str).strip().lower()
        if ans != "y":
            print("Cancelled.")
            return
    
    delete_url = f"{GRAPH_BASE}/me/drive/items/{item['id']}"
    api_delete(token, delete_url)
    print(f"✅ Deleted: {remote_path}")


def cmd_mkdir(token: str, remote_path: str, json_out: bool = False):
    """Create a folder (and parent folders) in OneDrive."""
    parts = [p for p in remote_path.strip("/").split("/") if p]
    if not parts:
        print("ERROR: Invalid path")
        sys.exit(1)
    
    # Build up path part by part
    current = ""
    for part in parts:
        parent_url = (f"{GRAPH_BASE}/me/drive/root/children"
                     if not current
                     else f"{GRAPH_BASE}/me/drive/root:/{current}:/children")
        
        data = {
            "name": part,
            "folder": {},
            "@microsoft.graph.conflictBehavior": "fail"
        }
        
        try:
            result = api_post(token, parent_url, data)
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 409:
                # Already exists — that's fine
                pass
            else:
                raise
        
        current = f"{current}/{part}".lstrip("/")
    
    # Fetch final item info
    url = f"{GRAPH_BASE}/me/drive/root:/{remote_path.strip('/')}"
    item = api_get(token, url)
    
    if json_out:
        print(json.dumps(item, indent=2))
    else:
        print(f"✅ Folder ready: /{remote_path.strip('/')}")


def cmd_search(token: str, query: str, json_out: bool = False):
    """Search for files and folders in OneDrive."""
    url = f"{GRAPH_BASE}/me/drive/root/search(q='{query}')"
    params = {"$select": "name,size,lastModifiedDateTime,folder,file,parentReference,webUrl", "$top": 50}
    
    data = api_get(token, url, params)
    items = data.get("value", [])
    
    if json_out:
        print(json.dumps(items, indent=2))
        return
    
    if not items:
        print(f"No results for: {query}")
        return
    
    print(f"\n🔍 Search results for '{query}':")
    print("-" * 70)
    
    for item in items:
        is_dir = "folder" in item
        icon = "📁" if is_dir else "📄"
        parent = item.get("parentReference", {}).get("path", "")
        # Strip the /drive/root: prefix from path
        parent = parent.replace("/drive/root:", "").replace("/drives/", "/")
        size_str = _human_size(item.get("size", 0)) if not is_dir else ""
        modified = item.get("lastModifiedDateTime", "")[:10]
        print(f"{icon} {item['name']}")
        print(f"   Path: {parent}/{item['name']}")
        print(f"   {'(folder)' if is_dir else size_str + ' | '}{modified}")
        print()
    
    print(f"Found: {len(items)} items")


def cmd_share(token: str, remote_path: str, link_type: str = "view", json_out: bool = False):
    """Create a sharing link for a file or folder."""
    url = f"{GRAPH_BASE}/me/drive/root:/{remote_path.strip('/')}"
    item = api_get(token, url)
    
    share_url = f"{GRAPH_BASE}/me/drive/items/{item['id']}/createLink"
    data = {
        "type": link_type,  # "view" or "edit"
        "scope": "anonymous"  # anyone with the link
    }
    
    result = api_post(token, share_url, data)
    link = result.get("link", {}).get("webUrl", "N/A")
    
    if json_out:
        print(json.dumps(result, indent=2))
    else:
        perm = "view-only" if link_type == "view" else "editable"
        print(f"✅ Sharing link ({perm}):")
        print(f"   {link}")


def cmd_info(token: str, remote_path: str, json_out: bool = False):
    """Get detailed info about a file or folder."""
    if remote_path.strip("/") == "":
        url = f"{GRAPH_BASE}/me/drive/root"
    else:
        url = f"{GRAPH_BASE}/me/drive/root:/{remote_path.strip('/')}"
    
    item = api_get(token, url)
    
    if json_out:
        print(json.dumps(item, indent=2))
        return
    
    is_dir = "folder" in item
    print(f"\n{'📁' if is_dir else '📄'} {item['name']}")
    print(f"   ID:       {item['id']}")
    print(f"   Type:     {'Folder' if is_dir else 'File'}")
    if not is_dir:
        print(f"   Size:     {_human_size(item.get('size', 0))}")
        print(f"   MIME:     {item.get('file', {}).get('mimeType', 'N/A')}")
    else:
        print(f"   Children: {item.get('folder', {}).get('childCount', 0)}")
    print(f"   Modified: {item.get('lastModifiedDateTime', 'N/A')[:19]}")
    print(f"   Created:  {item.get('createdDateTime', 'N/A')[:19]}")
    print(f"   Web URL:  {item.get('webUrl', 'N/A')}")


def cmd_whoami(token: str, json_out: bool = False):
    """Show current user info."""
    data = api_get(token, f"{GRAPH_BASE}/me")
    if json_out:
        print(json.dumps(data, indent=2))
    else:
        print(f"✅ Logged in as: {data.get('displayName')} <{data.get('mail') or data.get('userPrincipalName')}>")


def cmd_logout():
    """Remove saved tokens."""
    if TOKEN_FILE.exists():
        TOKEN_FILE.unlink()
        print("✅ Logged out (token removed)")
    else:
        print("Not logged in (no token found)")


# ─── Utilities ────────────────────────────────────────────────────────────────

def _human_size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


# ─── CLI ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="OneDrive CLI via Microsoft Graph API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Commands:
  list      List files/folders
  upload    Upload a local file
  download  Download a file
  delete    Delete a file or folder
  mkdir     Create a folder
  search    Search files
  share     Get a sharing link
  info      Get file/folder details
  whoami    Show logged-in user
  logout    Remove saved token
  
Examples:
  onedrive.py list
  onedrive.py list --folder Documents
  onedrive.py upload ~/report.pdf --dest Documents/Reports
  onedrive.py download Documents/report.pdf --out ./report.pdf
  onedrive.py delete old_file.txt --force
  onedrive.py mkdir Projects/2026/Q1
  onedrive.py search "quarterly report"
  onedrive.py share Documents/report.pdf --type edit
  onedrive.py info Documents/
        """
    )
    
    parser.add_argument("command", choices=[
        "list", "upload", "download", "delete", "mkdir",
        "search", "share", "info", "whoami", "logout"
    ])
    parser.add_argument("--folder", default="/", help="Folder path for list")
    parser.add_argument("--dest", help="Remote destination for upload")
    parser.add_argument("--out", help="Local output path for download")
    parser.add_argument("--type", dest="link_type", default="view",
                        choices=["view", "edit"], help="Sharing link type")
    parser.add_argument("--force", action="store_true", help="Skip confirmation")
    parser.add_argument("--json", action="store_true", dest="json_out", help="Output JSON")
    parser.add_argument("args", nargs="*", help="Positional arguments (path, query, etc.)")
    
    args = parser.parse_args()
    
    # Logout doesn't need a token
    if args.command == "logout":
        cmd_logout()
        return
    
    # Load config and get token
    config = load_config()
    token = get_access_token(config["client_id"])
    
    cmd = args.command
    pos = args.args
    
    if cmd == "list":
        folder = pos[0] if pos else args.folder
        cmd_list(token, folder, args.json_out)
    
    elif cmd == "upload":
        if not pos:
            parser.error("upload requires a local file path")
        cmd_upload(token, pos[0], args.dest or (pos[1] if len(pos) > 1 else None), args.json_out)
    
    elif cmd == "download":
        if not pos:
            parser.error("download requires a remote path")
        cmd_download(token, pos[0], args.out or (pos[1] if len(pos) > 1 else None), args.json_out)
    
    elif cmd == "delete":
        if not pos:
            parser.error("delete requires a remote path")
        cmd_delete(token, pos[0], args.force)
    
    elif cmd == "mkdir":
        if not pos:
            parser.error("mkdir requires a path")
        cmd_mkdir(token, pos[0], args.json_out)
    
    elif cmd == "search":
        if not pos:
            parser.error("search requires a query")
        cmd_search(token, " ".join(pos), args.json_out)
    
    elif cmd == "share":
        if not pos:
            parser.error("share requires a remote path")
        cmd_share(token, pos[0], args.link_type, args.json_out)
    
    elif cmd == "info":
        path = pos[0] if pos else "/"
        cmd_info(token, path, args.json_out)
    
    elif cmd == "whoami":
        cmd_whoami(token, args.json_out)


if __name__ == "__main__":
    main()
