---
name: ollama-token-tracker
description: Track Ollama Cloud API token usage with detailed breakdowns by time period and model. Use when monitoring token consumption, estimating costs, or analyzing usage patterns.
---

# Ollama Token Tracker

## Description

Tracks token usage for Ollama Cloud API calls with detailed breakdowns by time period and model. Helps monitor consumption and estimate remaining quota.

**Use when:**
- Checking current session token usage
- Monitoring daily/weekly consumption
- Analyzing usage by model
- Estimating token costs
- Logging manual token usage

**Don't use when:**
- Real-time streaming tracking → Use ollama_usage skill
- Setting up alerts → Use ollama_usage skill
- Needing depletion estimates → Use ollama_usage skill

## Setup

```bash
cd tools/ollama_token_tracker
chmod +x token_tracker_wrapper.sh
```

**Requirements:**
- Bash shell
- jq (for JSON processing)
- ~/.openclaw/data/ directory (auto-created)

## Usage

### Show Full Summary

```bash
./token_tracker_wrapper.sh
```

### Show Specific Time Periods

```bash
./token_tracker_wrapper.sh --today      # Today's usage
./token_tracker_wrapper.sh --week       # Past 7 days
./token_tracker_wrapper.sh --month     # This month
./token_tracker_wrapper.sh --session   # Current session
```

### Show Model Breakdown

```bash
./token_tracker_wrapper.sh --models
```

### Estimate Tokens

```bash
./token_tracker_wrapper.sh --estimate "Enter your text here"
```

### Log Manual Token Usage

```bash
./token_tracker_wrapper.sh --log "ollama-cloud/kimi-k2.5" 1000 500
```

## Examples

### Example 1: Check today's usage

```bash
./token_tracker_wrapper.sh --today
```

**Output:**
```
📅 Today:
   API Calls: 45
   Input Tokens: 89,230
   Output Tokens: 36,150
   Total Tokens: 125,400
```

### Example 2: View model breakdown

```bash
./token_tracker_wrapper.sh --models
```

**Output:**
```
🔍 By Model:
   kimi-k2.5
      Calls:   120 | Tokens:   456,000
   qwen3-coder
      Calls:    89 | Tokens:   234,500
   glm-5
      Calls:    45 | Tokens:   201,800
```

### Example 3: Estimate tokens for text

```bash
./token_tracker_wrapper.sh --estimate "This is a sample text for token estimation"
```

**Output:**
```
Estimated tokens: 11
Approximate cost: $0.0001
```

## Notes

- Data stored in: `~/.openclaw/data/ollama_token_usage.json`
- Token estimation is approximate (uses character-based heuristic)
- Tracks input and output tokens separately
- Can be integrated with OpenClaw for automatic logging
- Historical data persists across sessions

## Related

- ollama_usage skill - Real-time tracking with alerts
- Ollama Cloud pricing tiers
- Token counting methods (character-based vs BPE)
- Model-specific token efficiency
