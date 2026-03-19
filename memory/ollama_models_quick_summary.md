# Ollama Models Quick Summary for Subagent Selection

*Generated: 2026-03-18 | Source: Ollama Library (ollama.com/library)*

---

## Top 10 Most Popular Ollama Models (2026)

| Rank | Model | Pulls | Best For |
|------|-------|-------|----------|
| 1 | **llama3.1** | 111.4M | General purpose, tool use, multilingual |
| 2 | **deepseek-r1** | 80.1M | Reasoning, coding, math (distilled) |
| 3 | **llama3.2** | 61.1M | Edge devices, mobile (1B/3B) |
| 4 | **nomic-embed-text** | 58.5M | Embeddings, RAG, vector search |
| 5 | **gemma3** | 33.6M | Vision+text, single GPU deployment |
| 6 | **mistral** | 26.6M | Fast inference, function calling |
| 7 | **qwen2.5** | 24.5M | Multilingual (29+ langs), 128K context |
| 8 | **qwen3** | 24.3M | MoE architecture, thinking mode |
| 9 | **llama3** | 19.3M | General purpose (legacy) |
| 10 | **gemma2** | 18M | Lightweight, efficient |

---

## By Use Case

### 🧠 Reasoning & Coding
| Model | Size | Notes |
|-------|------|-------|
| deepseek-r1 | 1.5B-671B | Best reasoning, O3/Gemini 2.5 Pro level |
| qwen2.5-coder | 0.5B-32B | Code-specific, great for dev tasks |
| codellama | 7B-70B | Code generation & discussion |
| phi4 | 14B | Microsoft, reasoning & logic focus |

### ⚡ Fast/Lightweight (Edge/Mobile)
| Model | Size | Speed |
|-------|------|-------|
| llama3.2 | 1B, 3B | Ultra-fast, mobile-optimized |
| gemma3 | 270M-27B | 270M/1B for micro devices |
| tinyllama | 1.1B | Smallest usable LLM |
| phi3 | 3.8B, 14B | Microsoft lightweight |

### 🌍 Multilingual
| Model | Languages | Context |
|-------|-----------|---------|
| qwen2.5 | 29+ | 128K tokens |
| qwen3 | 29+ | MoE, thinking |
| llama3.1 | Major langs | 128K context |

### 👁️ Vision (Multimodal)
| Model | Sizes | Notes |
|-------|-------|-------|
| gemma3 | 4B-27B | Text + image, 128K context |
| llava | 7B-34B | Vision-language understanding |
| minicpm-v | 8B | Vision-language |

### 🔧 Tool Use / Function Calling
| Model | Notes |
|-------|-------|
| llama3.1 | State-of-the-art tool use |
| mistral | v0.3 supports function calling |
| qwen2.5 | Strong structured output (JSON) |
| deepseek-r1 | Advanced reasoning + tools |

### 📊 Embeddings
| Model | Size | Use |
|-------|------|-----|
| nomic-embed-text | - | High-performing, large context |
| mxbai-embed-large | 335M | SOTA from mixedbread.ai |

---

## Key Specs Quick Reference

| Model | Sizes | Context | License | Special Features |
|-------|-------|---------|---------|------------------|
| llama3.1 | 8B, 70B, 405B | 128K | Llama 3.1 | Tool use, multilingual |
| deepseek-r1 | 1.5B-671B | - | MIT | Reasoning, distilled variants |
| llama3.2 | 1B, 3B | 128K | Llama 3.2 | Edge-optimized |
| gemma3 | 270M-27B | 32K-128K | Gemma | Vision, 140+ languages |
| qwen2.5 | 0.5B-72B | 128K | Apache 2.0* | 18T tokens trained |
| qwen3 | 0.6B-235B | - | Apache 2.0 | MoE, thinking mode |
| mistral | 7B | 32K | Apache 2.0 | Function calling |
| phi4 | 14B | 16K | MIT | Reasoning, safety-aligned |

*3B and 72B under Qwen license

---

## OpenClaw Cloud Models Status

### Available Cloud Models (via ollama-cloud/*)
| Model | Status | Best For |
|-------|--------|----------|
| **kimi-k2.5** | ✅ Available | Long context, reasoning |
| **claude-sonnet-4-6** | ✅ Available | High-quality generation |

### Local vs Cloud Decision Matrix

| Scenario | Recommendation |
|----------|----------------|
| Fast iteration, low latency | Local (llama3.2:3b, mistral:7b) |
| Complex reasoning | Cloud (kimi-k2.5) or deepseek-r1:32b+ |
| Code generation | qwen2.5-coder:14b or cloud |
| Multilingual | qwen2.5:7b+ or llama3.1:8b |
| Vision tasks | gemma3:12b or cloud APIs |
| Embeddings | nomic-embed-text (local) |

---

## Subagent Model Selection Guide

### Quick Pick by Task

```
Task                          → Recommended Model
─────────────────────────────────────────────────
Simple Q&A, chat              → llama3.2:3b (fast)
Code review, generation       → qwen2.5-coder:14b
Complex reasoning             → deepseek-r1:32b
Tool use, agents              → llama3.1:8b
Multilingual                  → qwen2.5:7b
Vision + text                 → gemma3:12b
Embeddings/RAG                → nomic-embed-text
Memory-constrained            → gemma3:1b / llama3.2:1b
Maximum quality (local)       → deepseek-r1:70b
Maximum quality (cloud)       → ollama-cloud/kimi-k2.5
```

### Size vs Performance Trade-off

| Size | RAM Needed | Speed | Quality | Use Case |
|------|------------|-------|---------|----------|
| 1-3B | 2-4 GB | ⚡⚡⚡ | ⭐⭐ | Edge, quick tasks |
| 7-8B | 6-8 GB | ⚡⚡ | ⭐⭐⭐ | Balanced daily use |
| 14-32B | 12-24 GB | ⚡ | ⭐⭐⭐⭐ | Professional work |
| 70B+ | 48+ GB | 🐢 | ⭐⭐⭐⭐⭐ | Research, complex tasks |

---

## Command Quick Reference

```bash
# Pull a model
ollama pull llama3.1:8b

# Run interactively
ollama run deepseek-r1:14b

# Run with system prompt
ollama run qwen2.5:7b --system "You are a coding assistant"

# List local models
ollama list

# Remove model
ollama rm llama3.2:1b
```

---

*Last updated: 2026-03-18*
*Data source: Ollama Library (ollama.com)*
