#!/usr/bin/env python3
"""
Prompt Composer for Gemini System Prompts

Composes full Gemini system prompts from templates, with optional validation.
Usage:
  python prompt-composer.py --template code-generation --task "..." --context "..."
  python prompt-composer.py --template math-algo-verify --claims "claim1" --claims "claim2"
"""

import json
import argparse
from pathlib import Path
from typing import Optional, List

# Load templates
SCRIPT_DIR = Path(__file__).parent
TEMPLATE_PATH = SCRIPT_DIR.parent / "references" / "templates.json"

def load_templates() -> dict:
    """Load template definitions from JSON."""
    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def compose_prompt(
    template_name: str,
    task: str,
    context: Optional[str] = None,
    constraints: Optional[List[str]] = None,
    templates_dict: Optional[dict] = None,
) -> str:
    """
    Compose a full system prompt from a template.
    
    Args:
        template_name: Name of template (e.g. 'code-generation')
        task: Task description
        context: Optional additional context
        constraints: Optional list of hard constraints
        templates_dict: Pre-loaded templates (loads from file if None)
    
    Returns:
        Composed prompt string
    """
    if templates_dict is None:
        templates_dict = load_templates()
    
    base = templates_dict.get("base")
    template = templates_dict.get("templates", {}).get(template_name)
    
    if not template:
        raise ValueError(f"Template '{template_name}' not found. Available: {list(templates_dict.get('templates', {}).keys())}")
    
    # Build prompt
    parts = [
        base,
        template.get("system", ""),
        f"Task: {task}",
    ]
    
    if context:
        parts.append(f"Context: {context}")
    
    # Add constraints
    template_constraints = template.get("constraints", [])
    all_constraints = template_constraints + (constraints or [])
    if all_constraints:
        parts.append("Hard constraints:\n" + "\n".join(f"- {c}" for c in all_constraints))
    
    # Add output schema
    output_schema = template.get("output_schema", [])
    if output_schema:
        parts.append("Output schema:\n" + "\n".join(f"- {s}" for s in output_schema))
    
    # Final instruction
    parts.append("Keep answer compact.")
    
    return "\n\n".join(p for p in parts if p)

def main():
    parser = argparse.ArgumentParser(
        description="Compose Gemini system prompts from templates."
    )
    parser.add_argument(
        "--template",
        required=True,
        choices=["code-generation", "code-review", "math-algo-verify", "docs-condense", "ops-debug", "manim-educational"],
        help="Template to use"
    )
    parser.add_argument(
        "--task",
        required=True,
        help="Task description"
    )
    parser.add_argument(
        "--context",
        help="Additional context"
    )
    parser.add_argument(
        "--constraints",
        nargs="*",
        help="Additional hard constraints"
    )
    parser.add_argument(
        "--output",
        help="Output file (default: print to stdout)"
    )
    parser.add_argument(
        "--copy",
        action="store_true",
        help="Copy prompt to clipboard (requires pyperclip)"
    )
    
    args = parser.parse_args()
    
    # Convert template name from CLI format to JSON key format
    template_key = args.template.replace("-", "_")
    
    try:
        prompt = compose_prompt(
            template_name=template_key,
            task=args.task,
            context=args.context,
            constraints=args.constraints or [],
        )
        
        if args.output:
            Path(args.output).write_text(prompt, encoding="utf-8")
            print(f"✅ Prompt written to {args.output}")
        else:
            print("=" * 80)
            print("COMPOSED PROMPT:")
            print("=" * 80)
            print(prompt)
            print("=" * 80)
        
        if args.copy:
            try:
                import pyperclip
                pyperclip.copy(prompt)
                print("✅ Copied to clipboard")
            except ImportError:
                print("⚠️  pyperclip not installed; skipping clipboard copy")
    
    except ValueError as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
