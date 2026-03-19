# OpenClaw Unified Configuration Documentation

## Overview

The `config.yaml` file at `/home/node/.openclaw/workspace/config.yaml` serves as the **centralized configuration** for all OpenClaw settings. It consolidates previously scattered configurations from multiple JSON files into a single, hierarchical YAML file.

## Configuration Structure

```
config.yaml
├── meta              # Version tracking and system metadata
├── gateway           # Gateway server configuration
├── agents            # Agent defaults and individual agent settings
├── models            # Provider configurations and custom models
├── auth              # Authentication profiles
├── channels          # Communication integrations (Discord, Telegram)
├── tools             # Tool-specific settings
├── skills            # Skill enablement and categories
├── plugins           # Plugin configurations
├── commands          # Command behavior settings
├── session           # Session management
├── cron              # Scheduled background jobs
├── paths             # File system paths
├── external          # Third-party API configurations
└── user              # User preferences
```

## Key Sections

### 1. Gateway (`gateway`)
Controls the OpenClaw control UI and API server.
- **Port**: 18791
- **Mode**: local
- **Auth**: Token-based authentication
- **CORS**: Configured for local development

### 2. Agents (`agents`)
Defines default behaviors and individual agent configurations.
- **Primary Model**: `ollama-cloud/deepseek-v3.2`
- **Default Model**: `anthropic/claude-sonnet-4-6` (for main agent)
- **Concurrency**: 4 concurrent agents, 8 subagents
- **Heartbeat**: Every 1 hour

### 3. Models (`models`)
Configures AI model providers and their settings.

**Ollama Cloud (Primary)**
- Tier: Pro ($20/month, 50M weekly tokens)
- Preferred models: `nemotron-3-nano`, `minimax-m2.5` (token-efficient)
- Reasoning models: `deepseek-v3.2`, `glm-5`, `kimi-k2.5`

**VLLM (Local)**
- Endpoint: `http://mlml-turing-3:5252/v1`
- Model: GPT-OSS 120B

### 4. Channels (`channels`)
Communication platform integrations.

**Discord**
- Guild: 1281964529940435044
- Authorized User: 341531975544471554
- Streaming: partial

**Telegram**
- DM Policy: pairing
- Group Policy: allowlist

### 5. Tools (`tools`)
Tool-specific configurations.

**Web Search**
- Provider: Brave (primary), Tavily (alternative)
- Enabled: true

**Execution**
- Security: full
- Ask mode: off

### 6. Cron Jobs (`cron`)
Scheduled automated tasks.

**Daily Self-Improvement**
- Schedule: 3:00 AM daily (Asia/Seoul)
- Task: Research AI trends, GitHub projects, update knowledge base
- Model: gemini-2.5-flash
- Timeout: 600 seconds

### 7. Paths (`paths`)
Centralized path definitions for all tools and resources.

| Path | Location |
|------|----------|
| Workspace | `/home/node/.openclaw/workspace` |
| Skills | `/app/skills` |
| User Skills | `/home/node/.openclaw/workspace/skills` |
| Tools | `/home/node/.openclaw/workspace/tools` |
| Cache | `/home/node/.openclaw/workspace/cache` |
| Memory | `/home/node/.openclaw/workspace/memory` |

### 8. External APIs (`external`)
Third-party service configurations.

| Service | Key Setting |
|---------|-------------|
| Google Cloud | Project: gcallog, Location: us-central1 |
| Brave Search | API key required |
| Tavily Search | API key required |
| ElevenLabs | Preferred voice: Nova |

## Environment Variables

The following environment variables should be set (not stored in config.yaml):

```bash
export GATEWAY_TOKEN="your-gateway-token"
export OLLAMA_API_KEY="your-ollama-key"
export DISCORD_BOT_TOKEN="your-discord-token"
export TELEGRAM_BOT_TOKEN="your-telegram-token"
export BRAVE_API_KEY="your-brave-key"
export TAVILY_API_KEY="your-tavily-key"
export ELEVENLABS_API_KEY="your-elevenlabs-key"
```

## Model Aliases Quick Reference

| Alias | Full Model ID | Reasoning | Token Efficiency |
|-------|---------------|-----------|------------------|
| `sonnet` | anthropic/claude-sonnet-4-6 | No | Medium |
| `opus` | anthropic/claude-opus-4-6 | No | Low |
| `deepseek` | ollama-cloud/deepseek-v3.2 | Yes | Medium |
| `kimi` | ollama-cloud/kimi-k2.5 | Yes | Low |
| `glm` | ollama-cloud/glm-5 | Yes | Low |
| `qwen` | ollama-cloud/qwen3-coder:480b | No | Medium |
| `nemotron` | ollama-cloud/nemotron-3-nano | Yes | **High** ⭐ |
| `minimax` | ollama-cloud/minimax-m2.5 | Yes | **High** ⭐ |

## Migration Notes

This config.yaml consolidates settings from:
- `/home/node/.openclaw/openclaw.json` (main config)
- `/home/node/.openclaw/cron/jobs.json` (scheduled jobs)
- `/home/node/.openclaw/discord/` (Discord settings)
- `/home/node/.openclaw/telegram/` (Telegram settings)

## Usage

### Loading Configuration

```python
import yaml

with open('/home/node/.openclaw/workspace/config.yaml', 'r') as f:
    config = yaml.safe_load(f)

# Access settings
primary_model = config['agents']['defaults']['model']['primary']
gateway_port = config['gateway']['port']
```

### Updating Configuration

1. Edit `config.yaml` directly
2. Restart OpenClaw gateway if gateway settings changed
3. Changes to agent defaults apply to new sessions

## Security Considerations

- **Never commit API keys** to version control
- Use environment variables for sensitive values
- The `elevated` permissions are restricted to specific Discord user IDs
- Gateway token should be rotated periodically

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Gateway won't start | Check port 18791 availability |
| Model not found | Verify model ID in `models.providers` |
| Discord not responding | Check `DISCORD_BOT_TOKEN` env var |
| Cron job failing | Check job logs in `/home/node/.openclaw/logs/` |

## Future Enhancements

- [ ] Add validation schema for config.yaml
- [ ] Implement hot-reload for non-gateway settings
- [ ] Add config versioning and migration scripts
- [ ] Support for multiple workspace profiles