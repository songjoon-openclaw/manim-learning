# Obsidian Integration Skill

Interact with Obsidian vaults — read, write, search, and manage notes.
Supports both direct file access (always available) and Obsidian Local REST API (when plugin is installed).

## Quick Reference

The bridge script is at: `skills/obsidian/obsidian_bridge.py`
Config file: `skills/obsidian/config.json`
Default vault: `/home/node/ObsidianVault`

### Common Commands

```bash
# Check vault status
python3 skills/obsidian/obsidian_bridge.py status

# List all notes
python3 skills/obsidian/obsidian_bridge.py list

# List notes in a specific folder
python3 skills/obsidian/obsidian_bridge.py list "Projects"

# Read a note
python3 skills/obsidian/obsidian_bridge.py read "My Note"

# Read a note in a subfolder
python3 skills/obsidian/obsidian_bridge.py read "Projects/My Project"

# Create/overwrite a note
python3 skills/obsidian/obsidian_bridge.py write "New Note" "# Title\n\nContent here"

# Create a note with markdown
echo "# Hello\n\nThis is a note" | python3 skills/obsidian/obsidian_bridge.py write "My Note"

# Append to a note
python3 skills/obsidian/obsidian_bridge.py append "My Note" "New paragraph"

# Search all notes
python3 skills/obsidian/obsidian_bridge.py search "keyword"

# Create/append today's daily note
python3 skills/obsidian/obsidian_bridge.py daily "- Task completed today"

# Delete a note
python3 skills/obsidian/obsidian_bridge.py delete "Old Note"

# Show/change config
python3 skills/obsidian/obsidian_bridge.py config
python3 skills/obsidian/obsidian_bridge.py config --set-vault "/path/to/vault"
```

## Setup Instructions

### Method 1: File-Based (Always Works)

Set the vault path to where Obsidian stores notes:

```bash
python3 skills/obsidian/obsidian_bridge.py config --set-vault "/home/node/Documents/MyVault"
```

All operations work directly on the filesystem. Changes are immediately visible in Obsidian.

### Method 2: Obsidian Local REST API (Richer Integration)

1. Install Obsidian: https://obsidian.md/download
2. Open Settings → Community Plugins → Browse
3. Search for "Local REST API" and install it
4. Enable the plugin and note the API token
5. Configure:

```bash
python3 skills/obsidian/obsidian_bridge.py config \
  --set-vault "/path/to/vault" \
  --set-api-token "your-api-token-here" \
  --set-api-port 27123
```

The REST API enables: live sync, search via Obsidian's index, tag queries.

## Integration with OpenClaw Agent

When the user asks to:
- "Save this to Obsidian" → use `write` command
- "Check my notes about X" → use `search` command
- "Add to today's note" → use `daily` command
- "Read my note on Y" → use `read` command
- "List notes in Projects" → use `list "Projects"` command

Always use `exec` tool to run the bridge script. Example:

```python
# In the agent context:
exec: python3 /home/node/.openclaw/workspace/skills/obsidian/obsidian_bridge.py write "AI Notes/$(date +%Y-%m-%d)" "Content here"
```

## Vault Auto-Detection

The bridge auto-detects vaults by looking for:
1. `OBSIDIAN_VAULT` environment variable
2. `config.json` vault_path setting
3. Common paths: `~/Documents/Obsidian Vault`, `~/Obsidian`, `~/vault`, `~/notes`
4. Any directory containing `.obsidian/` folder

## Note Naming Conventions

- Use `/` for subfolders: `"Projects/My Project"`
- `.md` extension is auto-added if omitted
- Fuzzy matching: searching "Note" finds "My Note.md"

## Limitations

- **File-based mode**: Changes take effect immediately in filesystem but Obsidian may not auto-refresh in some modes — use sync with caution if Obsidian is running
- **REST API mode**: Requires Obsidian to be running and plugin enabled
- **No real-time watch**: For live sync, consider using inotify/watchdog scripts
- **Binary attachments**: Only markdown (.md) files are managed; images/PDFs need manual handling
