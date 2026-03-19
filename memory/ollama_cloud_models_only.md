# Ollama Cloud Models Research Report

**Research Date:** 2026-03-18  
**Scope:** Cloud-only models (excludes local models)  
**Focus:** Models with `:cloud` tag or `ollama-cloud/*` namespace

---

## Executive Summary

Ollama Cloud provides access to large-scale models that run on Ollama's infrastructure rather than local hardware. These models are available via API without requiring local downloads and are marked with the `:cloud` tag or hosted under the `ollama-cloud/*` namespace.

### Pricing Tiers

| Plan | Price | Concurrent Models | Usage Multiplier |
|------|-------|-------------------|------------------|
| Free | $0 | 1 | Baseline |
| Pro | $20/mo | 3 | 50x Free |
| Max | $100/mo | 10 | 5x Pro (250x Free) |

---

## Complete List of Cloud-Only Models

### 1. **kimi-k2.5** ⭐
- **Model ID:** `kimi-k2.5:cloud`
- **Provider:** Moonshot AI
- **Parameters:** ~1T total / 32B active (MoE)
- **Context Window:** 256K tokens (up to 1M with extrapolation)
- **Features:** vision, tools, thinking
- **Description:** Open-source native multimodal agentic model with instant and thinking modes
- **Best For:** Complex agentic tasks, vision-language understanding, coding
- **OpenClaw Status:** ✅ Already configured (current default)

### 2. **glm-5**
- **Model ID:** `glm-5`
- **Provider:** Z.ai
- **Parameters:** 744B total / 40B active (MoE)
- **Context Window:** 128K+ tokens
- **Features:** tools, thinking
- **Description:** Strong reasoning and agentic model for complex systems engineering
- **Benchmarks:**
  - AIME 2026 I: 92.7%
  - GPQA-Diamond: 86.0%
  - SWE-bench Verified: 77.8%
- **Best For:** Complex reasoning, math, coding, agentic tasks
- **Languages:** English, Chinese
- **OpenClaw Status:** ✅ Already configured

### 3. **qwen3-coder:480b-cloud**
- **Model ID:** `qwen3-coder:480b-cloud`
- **Provider:** Alibaba (Qwen team)
- **Parameters:** 480B total
- **Context Window:** 256K tokens (up to 1M with extrapolation)
- **Features:** tools, cloud
- **Description:** Most agentic code model in Qwen series with exceptional agentic capabilities
- **Best For:** Agentic coding, repository-scale understanding, software engineering
- **OpenClaw Status:** ⚠️ Can be added

### 4. **qwen3-coder:30b-cloud**
- **Model ID:** `qwen3-coder:30b-cloud` (also available as local `qwen3-coder:30b`)
- **Provider:** Alibaba (Qwen team)
- **Parameters:** 30B total / 3.3B active (MoE)
- **Context Window:** 256K tokens
- **Features:** tools
- **Description:** Efficient coding model with strong performance
- **Best For:** Coding tasks where efficiency matters
- **OpenClaw Status:** ⚠️ Can be added

### 5. **deepseek-r1-cloud variants**
- **Model ID:** Various (671b cloud version available)
- **Provider:** DeepSeek
- **Parameters:** Up to 671B
- **Features:** thinking
- **Description:** Open reasoning models with performance approaching O3 and Gemini 2.5 Pro
- **Best For:** Complex reasoning, math, coding
- **OpenClaw Status:** ⚠️ Can be added

### 6. **gemma3** (Cloud variants)
- **Model ID:** `gemma3` with cloud tag
- **Provider:** Google
- **Sizes:** 270M, 1B, 4B, 12B, 27B
- **Context Window:** 32K-128K tokens
- **Features:** vision, cloud (on larger variants)
- **Description:** Lightweight multimodal models built on Gemini technology
- **Best For:** Vision tasks, multilingual (140+ languages), edge deployment
- **OpenClaw Status:** ⚠️ Can be added

### 7. **gpt-oss**
- **Model ID:** `gpt-oss:20b`, `gpt-oss:120b`
- **Provider:** OpenAI
- **Parameters:** 20B, 120B
- **Features:** tools, thinking, cloud
- **Description:** Open-weight models for reasoning, agentic tasks, and developer use cases
- **Special:** MXFP4 quantization, configurable reasoning effort (low/medium/high)
- **Best For:** Agentic workflows, coding, reasoning
- **OpenClaw Status:** ⚠️ Can be added

### 8. **qwen3.5**
- **Model ID:** `qwen3.5` (various sizes: 0.8b to 122b)
- **Provider:** Alibaba (Qwen team)
- **Parameters:** Up to 397B-A17B (MoE)
- **Features:** vision, tools, thinking, cloud
- **Description:** Multimodal models with 201 languages support
- **Best For:** Multilingual tasks, vision-language, coding agents
- **OpenClaw Status:** ⚠️ Can be added

### 9. **qwen3-vl**
- **Model ID:** `qwen3-vl:235b-cloud`
- **Provider:** Alibaba (Qwen team)
- **Parameters:** Up to 235B
- **Context Window:** 256K tokens (up to 1M)
- **Features:** vision, tools, thinking, cloud
- **Description:** Most powerful vision-language model in Qwen family
- **Best For:** Visual agents, video understanding, OCR, spatial reasoning
- **OpenClaw Status:** ⚠️ Can be added

### 10. **devstral-small-2**
- **Model ID:** `devstral-small-2:24b-cloud`
- **Provider:** Mistral AI + All Hands AI
- **Parameters:** 24B
- **Context Window:** 128K tokens
- **Features:** vision, tools, cloud
- **Description:** Agentic LLM for software engineering tasks
- **Benchmarks:**
  - SWE Bench Verified: 65.8%
  - Terminal Bench: 32.0%
- **Best For:** AI code assistants, agentic coding
- **OpenClaw Status:** ✅ Already configured (mentioned in docs)

### 11. **devstral-2**
- **Model ID:** `devstral-2:123b-cloud`
- **Provider:** Mistral AI
- **Parameters:** 123B
- **Features:** tools, cloud
- **Description:** Larger version of Devstral for software engineering
- **Benchmarks:**
  - SWE Bench Verified: 72.2%
  - SWE Bench Multilingual: 61.3%
  - Terminal Bench: 40.5%
- **Best For:** Complex software engineering agents
- **OpenClaw Status:** ⚠️ Can be added

### 12. **qwen3-next**
- **Model ID:** `qwen3-next:80b-cloud`
- **Provider:** Alibaba (Qwen team)
- **Parameters:** 80B
- **Features:** tools, thinking, cloud
- **Description:** First installment in Qwen3-Next series with strong performance
- **Best For:** General tasks, coding, reasoning
- **OpenClaw Status:** ⚠️ Can be added

### 13. **deepseek-v3.1**
- **Model ID:** `deepseek-v3.1:671b-cloud`
- **Provider:** DeepSeek
- **Parameters:** 671B
- **Features:** tools, thinking, cloud
- **Description:** Hybrid model supporting both thinking and non-thinking modes
- **Best For:** Complex reasoning, agentic tasks
- **OpenClaw Status:** ⚠️ Can be added

### 14. **minimax-m2.5**
- **Model ID:** `minimax-m2.5`
- **Provider:** MiniMax
- **Features:** tools, thinking, cloud
- **Description:** State-of-the-art model for real-world productivity and coding
- **Best For:** Coding, agentic workflows
- **OpenClaw Status:** ⚠️ Can be added

### 15. **nemotron-3-super**
- **Model ID:** `nemotron-3-super:120b-cloud`
- **Provider:** NVIDIA
- **Parameters:** 120B (12B active)
- **Features:** tools, thinking, cloud
- **Description:** Open MoE model for complex multi-agent applications
- **Best For:** Multi-agent systems, enterprise applications
- **OpenClaw Status:** ⚠️ Can be added

### 16. **nemotron-3-nano**
- **Model ID:** `nemotron-3-nano` (4b, 30b cloud variants)
- **Provider:** NVIDIA
- **Features:** tools, thinking, cloud
- **Description:** Efficient agentic models
- **Best For:** Edge deployment, efficient agents
- **OpenClaw Status:** ⚠️ Can be added

### 17. **gemini-3-flash-preview**
- **Model ID:** `gemini-3-flash-preview`
- **Provider:** Google
- **Features:** vision, tools, thinking, cloud
- **Description:** Frontier intelligence built for speed at lower cost
- **Best For:** Fast inference, multimodal tasks
- **OpenClaw Status:** ⚠️ Can be added

### 18. **glm-4.6 / glm-4.7**
- **Model ID:** `glm-4.6`, `glm-4.7` (cloud variants)
- **Provider:** Z.ai
- **Features:** tools, thinking, cloud
- **Description:** Advanced agentic, reasoning and coding capabilities
- **Best For:** Coding, reasoning, agentic tasks
- **OpenClaw Status:** ⚠️ Can be added

### 19. **glm-4.7-flash**
- **Model ID:** `glm-4.7-flash`
- **Provider:** Z.ai
- **Parameters:** 30B class
- **Features:** tools, thinking
- **Description:** Strongest model in 30B class for lightweight deployment
- **Best For:** Balanced performance and efficiency
- **OpenClaw Status:** ⚠️ Can be added

### 20. **ministral-3**
- **Model ID:** `ministral-3` (3b, 8b, 14b cloud variants)
- **Provider:** Mistral AI
- **Features:** vision, tools, cloud
- **Description:** Edge deployment models
- **Best For:** On-device deployment, edge AI
- **OpenClaw Status:** ⚠️ Can be added

### 21. **cogito-2.1**
- **Model ID:** `cogito-2.1:671b-cloud`
- **Provider:** Deep Cogito
- **Parameters:** 671B
- **Features:** cloud
- **Description:** Hybrid reasoning models
- **Best For:** Complex reasoning tasks
- **OpenClaw Status:** ⚠️ Can be added

### 22. **rnj-1**
- **Model ID:** `rnj-1:8b-cloud`
- **Provider:** Essential AI
- **Parameters:** 8B
- **Features:** tools, cloud
- **Description:** Open-weight models optimized for code and STEM
- **Best For:** Coding, STEM tasks
- **OpenClaw Status:** ⚠️ Can be added

---

## Comparison Table

| Model | Params | Context | Vision | Tools | Thinking | Best Use Case | Cost Tier |
|-------|--------|---------|--------|-------|----------|---------------|-----------|
| kimi-k2.5 | 1T/32B | 256K-1M | ✅ | ✅ | ✅ | Agentic multimodal | High |
| glm-5 | 744B/40B | 128K+ | ❌ | ✅ | ✅ | Complex reasoning | High |
| qwen3-coder:480b | 480B | 256K-1M | ❌ | ✅ | ❌ | Agentic coding | High |
| qwen3-coder:30b | 30B/3.3B | 256K | ❌ | ✅ | ❌ | Efficient coding | Medium |
| deepseek-r1:671b | 671B | 128K+ | ❌ | ❌ | ✅ | Math/reasoning | High |
| gemma3:27b | 27B | 128K | ✅ | ❌ | ❌ | Vision/multilingual | Low |
| gpt-oss:120b | 120B | 128K | ❌ | ✅ | ✅ | Agentic dev tasks | Medium |
| qwen3.5:122b | 397B/17B | 256K | ✅ | ✅ | ✅ | Multilingual/VL | High |
| qwen3-vl:235b | 235B | 256K-1M | ✅ | ✅ | ✅ | Vision agents | High |
| devstral-small-2 | 24B | 128K | ✅ | ✅ | ❌ | Code agents | Medium |
| devstral-2 | 123B | 128K | ❌ | ✅ | ❌ | SWE agents | High |
| deepseek-v3.1 | 671B | 128K+ | ❌ | ✅ | ✅ | Hybrid reasoning | High |
| minimax-m2.5 | - | - | ❌ | ✅ | ✅ | Productivity | Medium |
| nemotron-3-super | 120B/12B | 128K | ❌ | ✅ | ✅ | Multi-agent | High |

---

## Subagent Selection Guide

### Quick Tasks (Fast, Cheap)
| Model | Why |
|-------|-----|
| gemma3:1b/4b | Lightweight, fast, 140+ languages |
| nemotron-3-nano:4b | Efficient, tool-capable |
| qwen3-coder:30b | MoE efficiency |

### Coding (Code Generation, Review)
| Model | Why |
|-------|-----|
| **qwen3-coder:480b-cloud** | Best agentic coding, SWE-bench leader |
| **devstral-2:123b-cloud** | #1 open source on SWE-bench (72.2%) |
| devstral-small-2:24b-cloud | Efficient code agents (65.8%) |
| glm-5 | Strong coding + reasoning (77.8% SWE-bench) |
| kimi-k2.5 | Coding with vision capabilities |

### Research (Deep Investigation)
| Model | Why |
|-------|-----|
| **kimi-k2.5** | 1M context, agentic swarm |
| **glm-5** | 128K+ context, strong reasoning |
| qwen3.5 | 201 languages, comprehensive |
| qwen3-vl | Long context + vision |

### Complex Reasoning (Math, Proofs)
| Model | Why |
|-------|-----|
| **glm-5** | 92.7% AIME, 86.0% GPQA |
| **deepseek-r1:671b** | Approaches O3/Gemini 2.5 Pro |
| deepseek-v3.1 | Hybrid thinking/non-thinking |
| kimi-k2.5 | Strong math + vision |

### Multilingual/Korean
| Model | Why |
|-------|-----|
| **qwen3.5** | 201 languages |
| **gemma3** | 140+ languages, lightweight |
| glm-5 | English + Chinese optimized |
| kimi-k2.5 | Strong multilingual |

### Vision/Multimodal
| Model | Why |
|-------|-----|
| **kimi-k2.5** | Native multimodal, agentic |
| **qwen3-vl:235b-cloud** | Most powerful VL in Qwen family |
| **qwen3.5** | Unified vision-language |
| gemma3:4b/12b/27b | Efficient vision models |
| devstral-small-2 | Vision + coding |

---

## OpenClaw Integration Status

### ✅ Already Configured
1. **kimi-k2.5:cloud** - Currently used as default model
2. **glm-5** - Available for complex reasoning tasks
3. **devstral-small-2:24b-cloud** - Mentioned in OpenClaw documentation

### ⚠️ Can Be Added
All other models listed above can be added to OpenClaw configuration. To add:

```yaml
# In OpenClaw config
models:
  - name: qwen3-coder-480b
    provider: ollama-cloud
    model_id: qwen3-coder:480b-cloud
    
  - name: devstral-2
    provider: ollama-cloud
    model_id: devstral-2:123b-cloud
```

### Limitations
1. **Concurrency:** Free plan = 1 concurrent model, Pro = 3, Max = 10
2. **Usage Limits:** Measured by GPU time, not tokens
3. **Session Limits:** Reset every 5 hours
4. **Weekly Limits:** Reset every 7 days
5. **Queue:** Requests beyond concurrency limit are queued

---

## Recommendations for OpenClaw

### Immediate Additions (High Value)
1. **qwen3-coder:480b-cloud** - Best-in-class coding agent
2. **devstral-2:123b-cloud** - Best SWE-bench performance
3. **qwen3-vl:235b-cloud** - Vision + agentic capabilities

### For Specific Use Cases
- **Math/Reasoning:** Add deepseek-r1:671b-cloud or deepseek-v3.1
- **Multilingual:** Add qwen3.5:122b-cloud
- **Fast/Cheap:** Add gemma3:4b/12b-cloud variants
- **Enterprise:** Add nemotron-3-super:120b-cloud

### Configuration Strategy
```
Default: kimi-k2.5:cloud (balanced, multimodal)
Coding: qwen3-coder:480b-cloud or devstral-2
Reasoning: glm-5 or deepseek-r1
Vision: qwen3-vl:235b-cloud
Fast tasks: gemma3:4b-cloud
```

---

## References

- Ollama Library: https://ollama.com/library
- Ollama Pricing: https://ollama.com/pricing
- Individual model pages on ollama.com/library/{model-name}

---

*Report generated by OpenClaw subagent for cloud model research*