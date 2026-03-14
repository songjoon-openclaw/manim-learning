# Gemini Prompt Best Practices

Tips for getting the best results from system prompt templates.

## Context Optimization

### Principle: Minimal but Complete

- Include only information the model doesn't already have
- Omit well-known concepts (e.g., don't explain "Python" to a code assistant)
- Reference external docs instead of copying them whole

### Examples

❌ **Too much context:**
```
Task: Write Python code that validates phone numbers. Python is a programming 
language that uses... [long explanation of Python]
```

✅ **Right amount:**
```
Task: Write a Python function to validate Korean phone numbers (010-XXXX-XXXX format).
Context: Must support variants without hyphens.
```

## Output Format Enforcement

### Principle: Explicit Labeling

Use labels and separators to force the exact format you need.

❌ **Vague output request:**
```
Summarize the main points.
```

✅ **Explicit format:**
```
Output format (REQUIRED):
- 5-bullet summary (numbered, each ≤ 15 words)
- One-paragraph explanation (max 5 sentences)
- Optional glossary (≤5 terms)
```

## Handling Uncertainty

### Principle: Confidence Tags

Ask the AI to label confidence levels rather than guessing.

❌ **Encourages hallucination:**
```
Tell me the definition of this term.
```

✅ **Safe uncertainty handling:**
```
Output format:
- Definition (if confident)
- Confidence level: HIGH | MEDIUM | LOW
- If LOW confidence, explain why and suggest where to verify
```

## Common Patterns

### Pattern: Conditional Correctness

For math/algorithm verification, ask the AI to flag assumptions:

```
Output format:
- Claim: [original statement]
- Label: CORRECT | CAUTION | WRONG
- Assumptions: [list any implicit conditions]
- Safer statement: [reworded to be precise]
```

### Pattern: Fail-Safe Defaults

For debugging, ask the AI to flag destructive operations:

```
Hard constraints:
- Flag any command that deletes, modifies, or overwrites data
- Provide rollback commands for risky operations
- Assume user is under time pressure; suggest exact commands, not alternatives
```

## Token Efficiency

### Principle: Reuse, Don't Regenerate

- Save successful prompts for repeated tasks
- Use `scripts/prompt-composer.py` to avoid manual retyping
- Cache results of expensive validation runs

### Typical Costs

| Task | Input Tokens | Output Tokens | Total |
|------|--------------|---------------|-------|
| Code gen (simple) | 500 | 800 | 1.3K |
| Code review | 800 | 400 | 1.2K |
| Math verify (5 claims) | 600 | 300 | 900 |
| Docs condense (2K words) | 1200 | 400 | 1.6K |
| Manim script | 700 | 1200 | 1.9K |
| **Session total** | **~3.8K** | **~3.1K** | **~6.9K** |

Most sessions fit comfortably under 10K tokens.

## Debugging Failed Prompts

### Checklist

1. **Did output schema get followed?** If not, try adding `(REQUIRED)` label.
2. **Was the task ambiguous?** Simplify or add context.
3. **Did the model hallucinate?** Add uncertainty labeling; ask for source attribution.
4. **Is the output too long?** Add "Keep answer compact" at the end.
5. **Did it miss an edge case?** Add explicit constraint for that case.

### Red Flags in Output

- Long explanations when you asked for "compact"
- Generic advice instead of specific answers
- Confidence-free statements ("I think..." without a label)
- Examples that don't match your format request

### Recovery Steps

1. Recompose the prompt with clearer output schema
2. Add an example of desired format (if simple enough)
3. Use a different template if available
4. Break the task into smaller sub-tasks

## Integration with OpenClaw

### Using in a Skill

```python
# In your skill's SKILL.md or scripts
import json
from pathlib import Path

# Load templates
templates_path = Path(__file__).parent.parent / "skills" / "gemini-prompts" / "references" / "templates.json"
with open(templates_path) as f:
    templates = json.load(f)

# Compose a prompt
base = templates["base"]
code_gen_template = templates["templates"]["code_generation"]
my_prompt = f"{base}\n{code_gen_template['system']}\n..."
```

### Using in OpenClaw Sessions

Store prompt templates in your workspace and reference them:

```bash
# In openclaw agent workflow
cat ~/.openclaw/workspace/skills/gemini-prompts/references/system-prompts.md | grep -A 20 "## Code Generation"
```

## Common Mistakes to Avoid

1. **Overly long base prompts**: Keep base under 100 words.
2. **Conflicting constraints**: Choose one approach per task.
3. **Vague output schemas**: Always include format examples or labels.
4. **Ignoring token costs**: Monitor API usage if repeatedly testing.
5. **Assuming the model will "just know"**: Always state assumptions explicitly.

## When to Create a New Template

Consider a new template if:
- A recurring task doesn't fit existing templates
- You keep rewriting the same prompt for the same task type
- Your output quality improves with a specific phrasing

Template PR welcome! See SKILL.md for contribution guidelines.
