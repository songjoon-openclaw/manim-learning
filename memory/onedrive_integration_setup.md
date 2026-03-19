# Microsoft OneDrive Integration Setup
_Created: 2026-03-18_

## Overview

OneDrive is integrated via the **Microsoft Graph API v1.0** using **OAuth2 device code flow** (MSAL). This approach works on headless/SSH environments without a browser on the server — the user authenticates once from any device.

**Files created:**
- `tools/onedrive/onedrive.py` — Python module (all core operations)
- `tools/onedrive/onedrive_wrapper.sh` — uv wrapper script (manages deps)
- `~/.openclaw/credentials/onedrive_config.json` — client ID (create manually)
- `~/.openclaw/credentials/onedrive_token.json` — OAuth token (auto-created on auth)

---

## Step 1: Register Azure App

> **One-time setup. ~5 minutes.**

### Register the App

1. Go to: **https://portal.azure.com** → sign in with your Microsoft account
2. Search for **"App registrations"** → **New registration**
3. Fill in:
   - **Name:** `OpenClaw OneDrive` (or any name)
   - **Supported account types:** Choose based on your needs:
     - Personal accounts only → "Personal Microsoft accounts only"
     - Work/school + personal → "Accounts in any organizational directory and personal Microsoft accounts"
   - **Redirect URI:** Leave blank (we'll add it next)
4. Click **Register**
5. Copy the **Application (client) ID** — you'll need this

### Configure Authentication

6. In your app, go to **Authentication** → **Add a platform** → **Mobile and desktop applications**
7. Check this redirect URI: `https://login.microsoftonline.com/common/oauth2/nativeclient`
8. Click **Configure**
9. Under **Advanced settings**, set **"Allow public client flows"** to **Yes**
10. Click **Save**

### Permissions (already granted by default)

The app uses **delegated permissions** (acts as the user). No admin consent needed:
- `Files.ReadWrite` — read/write OneDrive files
- `Files.ReadWrite.All` — read/write all accessible files
- `User.Read` — get user profile
- `offline_access` — refresh tokens (stay logged in)

**No client secret needed** — this uses the public client / device code flow.

---

## Step 2: Configure Client ID

Choose one method:

### Method A — Config file (recommended)
```bash
mkdir -p ~/.openclaw/credentials
echo '{"client_id": "YOUR-AZURE-APP-CLIENT-ID"}' > ~/.openclaw/credentials/onedrive_config.json
chmod 600 ~/.openclaw/credentials/onedrive_config.json
```

### Method B — Environment variable
```bash
export ONEDRIVE_CLIENT_ID="YOUR-AZURE-APP-CLIENT-ID"
# Add to ~/.bashrc or ~/.zshrc to persist
```

---

## Step 3: First Authentication

```bash
cd ~/workspace/tools/onedrive
./onedrive_wrapper.sh whoami
```

This will print a device code and URL:
```
========================================================
To sign in, use a web browser to open the page
https://microsoft.com/devicelogin and enter the code
XXXXXXXX to authenticate.
========================================================
```

1. Open that URL on **any device** (phone, laptop, etc.)
2. Enter the 8-character code
3. Sign in with your Microsoft account
4. Grant permissions

Token is saved to `~/.openclaw/credentials/onedrive_token.json` (chmod 600).  
**Subsequent runs use the cached token** — no re-auth needed until it expires (~90 days).

---

## Usage Reference

### Wrapper script
```bash
SCRIPT="/home/node/.openclaw/workspace/tools/onedrive/onedrive_wrapper.sh"
# or create an alias:
alias onedrive="$SCRIPT"
```

### List files
```bash
./onedrive_wrapper.sh list                    # root folder
./onedrive_wrapper.sh list Documents          # specific folder
./onedrive_wrapper.sh list "Documents/2026"   # subfolder
./onedrive_wrapper.sh list --json             # JSON output
```

### Upload files
```bash
./onedrive_wrapper.sh upload ~/report.pdf                      # upload to root
./onedrive_wrapper.sh upload ~/report.pdf --dest Documents/    # upload to folder
./onedrive_wrapper.sh upload ~/big_video.mp4 --dest Videos/    # large files auto-use resumable upload
```

### Download files
```bash
./onedrive_wrapper.sh download Documents/report.pdf           # saves as report.pdf
./onedrive_wrapper.sh download Documents/report.pdf --out /tmp/r.pdf  # custom output
```

### Delete files/folders
```bash
./onedrive_wrapper.sh delete old_file.txt             # prompts for confirmation
./onedrive_wrapper.sh delete old_folder/ --force      # no confirmation
```

### Create folders
```bash
./onedrive_wrapper.sh mkdir Projects                     # single folder
./onedrive_wrapper.sh mkdir Projects/2026/Q1             # nested (creates all)
```

### Search
```bash
./onedrive_wrapper.sh search "quarterly report"
./onedrive_wrapper.sh search "*.pdf"                     # search by extension
./onedrive_wrapper.sh search "meeting notes" --json      # JSON output
```

### Sharing links
```bash
./onedrive_wrapper.sh share Documents/report.pdf             # view-only link
./onedrive_wrapper.sh share Documents/report.pdf --type edit # editable link
```

### File/folder info
```bash
./onedrive_wrapper.sh info Documents/report.pdf     # file details
./onedrive_wrapper.sh info Documents/               # folder details
./onedrive_wrapper.sh info /                         # root info
```

### Account info
```bash
./onedrive_wrapper.sh whoami    # shows logged-in account
./onedrive_wrapper.sh logout    # removes saved token
```

### JSON output (for scripting)
Any command supports `--json` for machine-readable output:
```bash
./onedrive_wrapper.sh list Documents --json | jq '.[].name'
./onedrive_wrapper.sh info report.pdf --json | jq '.size'
```

---

## Python Module Usage

For direct use in Python scripts:

```python
import sys
sys.path.insert(0, "/home/node/.openclaw/workspace/tools/onedrive")

# With uv or in an env with msal+requests installed:
from onedrive import get_access_token, load_config, cmd_list, cmd_upload

config = load_config()
token = get_access_token(config["client_id"])

# List root
cmd_list(token, "/")

# Upload
cmd_upload(token, "/local/path/file.pdf", dest="Documents/Reports")

# Search
cmd_search(token, "quarterly report")
```

---

## File Structure

```
tools/onedrive/
├── onedrive.py           # Main Python module
└── onedrive_wrapper.sh   # uv-based runner

~/.openclaw/credentials/
├── onedrive_config.json  # {"client_id": "..."} — create manually
└── onedrive_token.json   # OAuth token — auto-created, chmod 600
```

---

## Technical Details

### Authentication Flow (MSAL Device Code)
1. App calls Microsoft identity platform with app's client_id
2. Platform returns `device_code` + `user_code` + login URL
3. User visits URL and enters code on any device
4. App polls Microsoft until user completes auth
5. Platform returns `access_token` + `refresh_token`
6. Tokens cached to disk (serialized MSAL token cache)
7. On subsequent calls: silent token refresh using `refresh_token`
8. Refresh tokens are valid ~90 days; access tokens ~1 hour

### API Base
- **Microsoft Graph API v1.0**: `https://graph.microsoft.com/v1.0`
- All OneDrive operations use `/me/drive/root` path prefix
- File paths: `/me/drive/root:/path/to/file`

### Upload Strategy
| File size | Method |
|-----------|--------|
| < 4 MB | Simple PUT to `/content` endpoint |
| ≥ 4 MB | Resumable upload session (10MB chunks) |

### Supported Account Types
- ✅ Personal Microsoft accounts (Outlook.com, Hotmail, etc.)
- ✅ Work/school accounts (Microsoft 365, Azure AD)
- ✅ Both, if app registered with "Any Microsoft account" type

---

## Security Notes

- Token file stored at `~/.openclaw/credentials/onedrive_token.json`
- File permissions automatically set to `chmod 600` (owner read/write only)
- Config file also stored in credentials dir (Git-ignored)
- No client secret — uses public client flow (more secure for desktop apps)
- Token cache uses MSAL's built-in serialization format

---

## Limitations

1. **No real-time sync** — this is a CLI tool, not a sync daemon
2. **No conflict resolution** — upload uses `replace` strategy by default
3. **Anonymous sharing links** — `cmd_share` creates public links; for org-internal links, modify `scope` to `"organization"`
4. **Search scope** — searches only within the authenticated user's own OneDrive
5. **No SharePoint** — for SharePoint document libraries, different endpoints needed (`/sites/{site-id}/drives`)
6. **Rate limits** — Microsoft Graph has service-protection limits; heavy bulk operations may get throttled (HTTP 429)
7. **Large folder listing** — list only fetches first 200 items; pagination not implemented yet

---

## Troubleshooting

### "Client ID not configured"
→ Create `~/.openclaw/credentials/onedrive_config.json` with your Azure app client ID

### "Authentication failed: invalid_client"
→ Check the client ID is correct; ensure "Allow public client flows" is enabled in Azure portal

### "Authentication failed: unauthorized_client"
→ Make sure you added the native redirect URI in Authentication settings

### "HTTP 401 Unauthorized"
→ Token may be corrupted; run `onedrive_wrapper.sh logout` then re-authenticate

### "HTTP 403 Forbidden" on sharing
→ Personal accounts may require the OneDrive plan to support anonymous links; try `--type view` first

### "uv not found"
→ Install uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`

---

## Related Files

- `memory/google_calendar_integration_setup.md` — similar setup for Google Calendar
- `tools/gcal/gcal_wrapper.sh` — reference for the gcal pattern this follows
