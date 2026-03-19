---
name: ollama-usage
description: Real-time Ollama Cloud token usage tracking with alerts and depletion estimates. Use when monitoring quota limits, checking tier status, or needing usage alerts.
---

# Ollama Usage

## Description

Real-time tracking of Ollama Cloud token usage with accurate estimates, tier-based monitoring, and alert system for approaching limits.

**Use when:**
- Checking current tier status and limits
- Monitoring quota depletion
- Setting up usage alerts
- Estimating time until reset
- Needing visual progress indicators

**Don't use when:**
- Historical usage analysis → Use ollama_token_tracker
- Model-specific breakdowns → Use ollama_token_tracker
- Simple session summaries → Use ollama_token_tracker

## Setup

```bash
cd tools/ollama_usage
chmod +x realtime_tracker_wrapper.sh
```

**Requirements:**
- Bash shell
- jq (for JSON processing)
- ~/.openclaw/data/ directory (auto-created)

## Usage

### Show Current Usage

```bash
./realtime_tracker_wrapper.sh
```

### Show Usage for Specific Tier

```bash
./realtime_tracker_wrapper.sh --tier free    # Free tier
./realtime_tracker_wrapper.sh --tier pro     # Pro tier (default)
./realtime_tracker_wrapper.sh --tier max     # Max tier
```

### Show Depletion Estimate

```bash
./realtime_tracker_wrapper.sh --estimate
```

### Check Alert Status

```bash
./realtime_tracker_wrapper.sh --alert
```

### Log Manual Usage

```bash
./realtime_tracker_wrapper.sh --log "ollama-cloud/kimi-k2.5" 5000
```

### Output as JSON

```bash
./realtime_tracker_wrapper.sh --json
```

## Examples

### Example 1: Check Pro tier status

```bash
./realtime_tracker_wrapper.sh --tier pro
```

**Output:**
```
💎 Tier: PRO

📅 Daily Usage:
   8,234,567 / 10,000,000 tokens
   ████████████████████░░░░░░░░░░ 82.3%
   Remaining: 1,765,433 tokens

📆 Weekly Usage:
   42,234,567 / 50,000,000 tokens
   ████████████████████████░░░░░░░░ 84.5%

🟠 Status: HIGH
   ⚠️  Consider reducing usage
```

### Example 2: Check alert status

```bash
./realtime_tracker_wrapper.sh --alert
```

**Output:**
```
Status: 🟠 HIGH (82% of daily limit)
Recommendation: Switch to lighter models
Next reset: 4 days, 12 hours
```

### Example 3: Get JSON output for scripting

```bash
./realtime_tracker_wrapper.sh --json | jq '.daily.percentage'
```

**Output:**
```
82.3
```

## Notes

- Tier limits: Free (1M/day, 5M/week), Pro (10M/day, 50M/week), Max (50M/day, 250M/week)
- Status levels: 🟢 Normal (<50%), 🟡 Moderate (50-75%), 🟠 High (75-90%), 🔴 Critical (>90%)
- Data stored in: `~/.openclaw/data/ollama_realtime_usage.json`
- Reset times shown in local timezone
- Can auto-suggest lighter models when usage is high

## Related

- ollama_token_tracker skill - Historical usage analysis
- Ollama Cloud pricing: https://ollama.com/pricing
- Token-efficient models: nemotron-3-nano, minimax-m2.5
- Token-heavy models: qwen3-coder:480b, glm-5
