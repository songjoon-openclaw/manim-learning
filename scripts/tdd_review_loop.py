#!/usr/bin/env python3
"""
TDD Review Loop: Gemini generates code, reviews itself, iterates until perfect.

Process:
1) Generate: Gemini creates test + implementation
2) Review: Gemini reviews its own code for issues
3) Improve: Gemini fixes issues based on review
4) Test: Run all tests to verify
5) Repeat: Up to 3 iterations if tests fail
"""

import subprocess
import sys
import os
from pathlib import Path

# System prompts for each stage
SYSTEM_PROMPT_BASE = """You are a precision assistant.

Priorities (in order):
1. Correctness
2. Brevity
3. Actionable output

Rules:
- Do not hallucinate. If unsure, state uncertainty explicitly.
- Follow requested output schema exactly.
- Keep output concise; avoid motivational filler."""

PROMPT_GENERATE = """Role: Senior implementation assistant.
Task: Produce production-ready code with test-driven development.

Output format (CRITICAL - DO NOT DEVIATE):

--- TEST FILE START ---
[complete pytest-compatible test code]
--- TEST FILE END ---

--- IMPLEMENTATION START ---
[complete Python implementation that PASSES all tests]
--- IMPLEMENTATION END ---

Constraints:
- Test file must be syntactically correct Python
- Implementation must pass ALL tests when run
- No TODOs, no placeholders, no explanations
- Assume: pytest test_*.py -v"""

PROMPT_REVIEW = """Role: Strict code reviewer.
Task: Review the code generated above for bugs, edge cases, security issues.

Analyze:
1) Are all test cases covered?
2) Are there edge cases not tested?
3) Does implementation match all requirements?
4) Are there performance issues?
5) Any security concerns?

Output format (REQUIRED):

--- ISSUES FOUND ---
[list issues, or "No issues found" if perfect]
--- ISSUES END ---

--- RECOMMENDATIONS ---
[specific improvements, or "Code is production-ready" if none]
--- RECOMMENDATIONS END ---

If NO issues found, output:
--- ISSUES FOUND ---
No issues found
--- ISSUES END ---

--- RECOMMENDATIONS ---
Code is production-ready
--- RECOMMENDATIONS END ---"""

PROMPT_IMPROVE = """Role: Senior implementation assistant.
Task: Fix the issues identified in the review.

Based on the review above, improve the code:
- Add missing test cases
- Fix edge cases
- Improve performance
- Fix security issues

Output format (EXACTLY the same as generation):

--- TEST FILE START ---
[improved test file]
--- TEST FILE END ---

--- IMPLEMENTATION START ---
[improved implementation]
--- IMPLEMENTATION END ---

Constraints:
- Keep all previously passing tests
- Add new tests for identified gaps
- NO explanations or commentary
- Code must be production-ready"""


def call_gemini(prompt: str, system: str = SYSTEM_PROMPT_BASE) -> str:
    """Call Gemini API via CLI."""
    full_prompt = f"{system}\n\n{prompt}"
    
    result = subprocess.run(
        ["gemini", "--model=gemini-2.5-flash", full_prompt],
        capture_output=True,
        text=True,
        env={
            **os.environ,
            "GOOGLE_GENAI_USE_VERTEXAI": "true",
            "GOOGLE_CLOUD_PROJECT": "gcallog",
            "GOOGLE_CLOUD_LOCATION": "us-central1",
            "PATH": "/home/node/google-cloud-sdk/bin:" + os.environ.get("PATH", ""),
        },
    )
    
    if result.returncode != 0:
        print(f"❌ Gemini call failed: {result.stderr}")
        sys.exit(1)
    
    return result.stdout


def extract_section(text: str, start_marker: str, end_marker: str) -> str:
    """Extract section between markers."""
    start_idx = text.find(start_marker)
    end_idx = text.find(end_marker)
    
    if start_idx == -1 or end_idx == -1:
        return ""
    
    start_idx += len(start_marker)
    return text[start_idx:end_idx].strip()


def save_code(response: str, test_file: str, impl_file: str) -> bool:
    """Save test and implementation files from Gemini response."""
    test_code = extract_section(response, "--- TEST FILE START ---", "--- TEST FILE END ---")
    impl_code = extract_section(response, "--- IMPLEMENTATION START ---", "--- IMPLEMENTATION END ---")
    
    if not test_code or not impl_code:
        print("❌ Failed to extract code from Gemini response")
        return False
    
    Path(test_file).write_text(test_code)
    Path(impl_file).write_text(impl_code)
    
    return True


def run_tests(test_file: str) -> bool:
    """Run tests and return True if all pass."""
    # Extract module name from test file
    module_name = Path(test_file).stem.replace("test_", "")
    module_path = Path(test_file).parent / f"{module_name}.py"
    
    # Run tests manually (no pytest dependency)
    try:
        result = subprocess.run(
            ["python3", "-c", f"""
import sys
sys.path.insert(0, '.')
exec(open('{test_file}').read())

# Run all test functions
import inspect
for name, obj in inspect.getmembers(sys.modules['__main__']):
    if name.startswith('test_') and callable(obj):
        try:
            obj()
            print(f'✅ {{name}}')
        except AssertionError as e:
            print(f'❌ {{name}}: {{e}}')
            sys.exit(1)
        except Exception as e:
            print(f'❌ {{name}}: {{e}}')
            sys.exit(1)
"""],
            capture_output=True,
            text=True,
            cwd=Path(test_file).parent,
            timeout=10,
        )
        
        print(result.stdout)
        return result.returncode == 0
    
    except Exception as e:
        print(f"❌ Test execution failed: {e}")
        return False


def run_tdd_loop(
    task_description: str,
    requirements: list,
    test_file: str,
    impl_file: str,
    max_iterations: int = 3,
) -> bool:
    """Run complete TDD loop: Generate → Review → Improve → Test."""
    
    print("=" * 60)
    print("🚀 STARTING TDD REVIEW LOOP")
    print("=" * 60)
    
    # Iteration counter
    iteration = 0
    
    while iteration < max_iterations:
        iteration += 1
        print(f"\n📍 Iteration {iteration}/{max_iterations}\n")
        
        # Step 1: Generate
        print("1️⃣  [GENERATE] Gemini creating test + implementation...")
        prompt_gen = f"""Task: {task_description}

Requirements:
{chr(10).join(f'- {r}' for r in requirements)}

{PROMPT_GENERATE}"""
        
        response_gen = call_gemini(prompt_gen)
        
        if not save_code(response_gen, test_file, impl_file):
            print("❌ Failed to save code")
            return False
        
        print("✅ Code generated and saved")
        
        # Step 2: Review
        print("\n2️⃣  [REVIEW] Gemini reviewing its own code...")
        prompt_review = f"""Generated test file:
```python
{Path(test_file).read_text()}
```

Generated implementation:
```python
{Path(impl_file).read_text()}
```

{PROMPT_REVIEW}"""
        
        response_review = call_gemini(prompt_review)
        
        issues = extract_section(response_review, "--- ISSUES FOUND ---", "--- ISSUES END ---")
        recommendations = extract_section(response_review, "--- RECOMMENDATIONS ---", "--- RECOMMENDATIONS END ---")
        
        print(f"\n📋 Review Results:")
        print(f"Issues: {issues}")
        print(f"Recommendations: {recommendations}")
        
        # Step 3: Test
        print("\n3️⃣  [TEST] Running tests...")
        tests_pass = run_tests(test_file)
        
        if tests_pass:
            print("\n✅ ALL TESTS PASSED!")
            print("=" * 60)
            print("🎉 TDD LOOP COMPLETE - CODE IS PRODUCTION READY")
            print("=" * 60)
            return True
        
        # Step 4: Check if issues found
        if "No issues found" in issues:
            print("\n⚠️  Code has issues but Gemini didn't catch them.")
            print("❌ Tests failed - Manual inspection needed")
            return False
        
        # Step 5: Improve (if tests failed and issues found)
        if iteration < max_iterations:
            print(f"\n4️⃣  [IMPROVE] Gemini fixing issues... (Iteration {iteration + 1}/{max_iterations})")
            prompt_improve = f"""Original requirements:
{chr(10).join(f'- {r}' for r in requirements)}

Current test file:
```python
{Path(test_file).read_text()}
```

Current implementation:
```python
{Path(impl_file).read_text()}
```

Issues found in review:
{issues}

Recommendations:
{recommendations}

{PROMPT_IMPROVE}"""
            
            response_improve = call_gemini(prompt_improve)
            
            if not save_code(response_improve, test_file, impl_file):
                print("❌ Failed to save improved code")
                return False
            
            print("✅ Code improved")
        else:
            print("\n❌ Max iterations reached. Tests still failing.")
            return False
    
    return False


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="TDD Review Loop with Gemini")
    parser.add_argument("--description", required=True, help="Task description")
    parser.add_argument("--requirements", nargs="+", required=True, help="Requirements list")
    parser.add_argument("--test-file", required=True, help="Test file path")
    parser.add_argument("--impl-file", required=True, help="Implementation file path")
    parser.add_argument("--iterations", type=int, default=3, help="Max iterations")
    
    args = parser.parse_args()
    
    # Create directories if needed
    Path(args.test_file).parent.mkdir(parents=True, exist_ok=True)
    
    success = run_tdd_loop(
        task_description=args.description,
        requirements=args.requirements,
        test_file=args.test_file,
        impl_file=args.impl_file,
        max_iterations=args.iterations,
    )
    
    sys.exit(0 if success else 1)
