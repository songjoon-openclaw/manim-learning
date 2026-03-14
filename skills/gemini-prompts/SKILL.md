---
name: gemini-prompts
description: System prompt templates and patterns for Gemini API calls. Use when composing precise, role-specific Gemini instructions for code generation, code review, math/algorithm validation, documentation, operational debugging, and Manim educational scripts.
metadata: {"openclaw": {"requires": {"env": ["GOOGLE_GENAI_USE_VERTEXAI"], "config": ["gateway.enabled"]}}}
---

# Gemini System Prompt Library

Structured prompt templates for reliable, consistent Gemini API interactions across multiple domains.

## Quick Start

Choose your task type, load the corresponding system prompt template, and compose the full prompt using the pattern:

```
[BASE] + [ROLE_TEMPLATE] + Task + Context + Constraints + Output Format + "Keep answer compact."
```

## Templates by Task Type

### 1. Code Generation
**Use when:** Writing production-ready code from a specification.
- **System prompt**: `references/system-prompts.md#code-generation`
- **Output schema**: Summary (≤3 lines), full code, self-check bullets
- **Example**: `prompts/examples/code-gen-example.md`

### 2. Code Review / Validation
**Use when:** Auditing code for bugs, security, performance.
- **System prompt**: `references/system-prompts.md#code-review`
- **Output schema**: Verdict (PASS|PASS_WITH_FIXES|FAIL), critical issues (max 5), patches
- **Example**: `prompts/examples/review-example.md`

### 3. Math / Algorithm Verification
**Use when:** Checking mathematical claims, proofs, or algorithm correctness.
- **System prompt**: `references/system-prompts.md#math-algo-verify`
- **Output schema**: Per-claim labels (CORRECT|CAUTION|WRONG), reason (1-2 lines), safer replacement
- **Example**: `prompts/examples/math-verify-example.md`

### 4. Documentation Condensation
**Use when:** Compressing long documentation to essentials.
- **System prompt**: `references/system-prompts.md#docs-condense`
- **Output schema**: 5-bullet summary, one-paragraph explanation, optional glossary (≤5 terms)
- **Example**: `prompts/examples/docs-example.md`

### 5. Operations / Debugging
**Use when:** Diagnosing system failures and producing recovery procedures.
- **System prompt**: `references/system-prompts.md#ops-debug`
- **Output schema**: Root cause (1 line), exact command(s), success signal, rollback command (if risky)
- **Example**: `prompts/examples/ops-example.md`

### 6. Manim Educational Script
**Use when:** Creating scene-based educational animations with correct mathematics.
- **System prompt**: `references/system-prompts.md#manim-educational`
- **Output schema**: Scene storyboard (6-10 scenes), full Python code, accuracy checklist
- **Example**: `prompts/examples/manim-example.md`

## How to Use

### Option A: Manual Composition
1. Read the relevant section in `references/system-prompts.md`
2. Compose your full prompt following the pattern above
3. Call Gemini API with your prompt
4. Expect output in the specified schema

### Option B: Automated Composition (CLI)
Use the `prompt-composer.py` script to build and validate prompts:

```bash
python scripts/prompt-composer.py \
  --template code-generation \
  --task "Write a Python function that validates Korean phone numbers" \
  --context "Must support 010-XXXX-XXXX format"
```

See `scripts/prompt-composer.py` for full documentation.

## Reference Files

- **`references/system-prompts.md`**: Full text of all system prompt templates (copy-paste ready)
- **`references/templates.json`**: JSON schema for programmatic prompt assembly
- **`references/best-practices.md`**: Tips for context optimization, output enforcement, and uncertainty handling
- **`prompts/examples/`**: Complete worked examples for each template

## Key Principles

1. **Precision over length**: Specify exactly what you want; brevity reduces errors.
2. **Role clarity**: State the AI's role upfront (e.g., "Senior implementation assistant").
3. **Output schema enforcement**: Always specify format (bullets, JSON, code + commentary, etc.).
4. **Uncertainty handling**: Ask the AI to label confidence explicitly ("I'm 90% confident because...").
5. **Fail-safe defaults**: When unsure, ask one clarifying question rather than guessing.

## Typical Token Costs (Gemini 2.5 Flash)

| Task Type | Approx Input Tokens | Approx Output Tokens |
|-----------|---------------------|----------------------|
| Code generation (simple) | 500 | 800 |
| Code review (small file) | 800 | 400 |
| Math validation (5 claims) | 600 | 300 |
| Docs condense (2k words) | 1200 | 400 |
| Manim script (full) | 700 | 1200 |

Total per session typically **2-5K tokens** (highly efficient).

## When NOT to Use These Templates

- Real-time interactive debugging (use heartbeats or direct prompts instead)
- Tasks requiring specialized domain knowledge not in the prompt
- One-off utility scripts (prefer inline reasoning over formal templates)

## Integration with OpenClaw

These templates are designed for use within OpenClaw sessions. Load via:

```python
# Example: Load code-generation template
with open("~/.openclaw/skills/gemini-prompts/references/system-prompts.md") as f:
    content = f.read()
    # Extract "## Code Generation" section
```

Or install from ClawHub and use directly in your workspace:

```bash
clawhub install gemini-prompts
```
