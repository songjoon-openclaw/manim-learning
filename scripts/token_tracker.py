#!/usr/bin/env python3
"""
Token Tracker for Gemini API calls.

Measures and logs token usage for each task, providing insights into cost/efficiency.
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Optional
import subprocess


class TokenTracker:
    """Track token usage across Gemini API calls."""
    
    def __init__(self, log_file: str = "token_usage.jsonl"):
        self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
    
    def call_gemini_and_track(
        self,
        task_name: str,
        prompt: str,
        model: str = "gemini-2.5-flash",
    ) -> tuple[str, dict]:
        """
        Call Gemini API with REST endpoint to capture token usage.
        
        Returns: (response_text, usage_metadata)
        """
        
        # Prepare API request
        api_endpoint = "https://us-central1-aiplatform.googleapis.com/v1/projects/gcallog/locations/us-central1/publishers/google/models/gemini-2.5-flash:generateContent"
        
        request_body = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": prompt}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 1.0,
                "maxOutputTokens": 4096,
            }
        }
        
        # Get auth token
        auth_result = subprocess.run(
            ["gcloud", "auth", "application-default", "print-access-token"],
            capture_output=True,
            text=True,
        )
        
        if auth_result.returncode != 0:
            raise RuntimeError("Failed to get auth token")
        
        access_token = auth_result.stdout.strip()
        
        # Call API
        api_call = subprocess.run(
            [
                "curl",
                "-X", "POST",
                api_endpoint,
                f"-H", "Authorization: Bearer {access_token}",
                "-H", "Content-Type: application/json",
                "-d", json.dumps(request_body),
            ],
            capture_output=True,
            text=True,
        )
        
        if api_call.returncode != 0:
            raise RuntimeError(f"API call failed: {api_call.stderr}")
        
        response = json.loads(api_call.stdout)
        
        # Extract response text
        response_text = ""
        if "candidates" in response and len(response["candidates"]) > 0:
            candidate = response["candidates"][0]
            if "content" in candidate and "parts" in candidate["content"]:
                for part in candidate["content"]["parts"]:
                    if "text" in part:
                        response_text += part["text"]
        
        # Extract usage metadata
        usage = response.get("usageMetadata", {})
        usage_record = {
            "task_name": task_name,
            "model": model,
            "timestamp": datetime.now().isoformat(),
            "prompt_tokens": usage.get("promptTokenCount", 0),
            "output_tokens": usage.get("candidatesTokenCount", 0),
            "total_tokens": usage.get("totalTokenCount", 0),
        }
        
        # Log to file
        self._log_usage(usage_record)
        
        return response_text, usage_record
    
    def _log_usage(self, record: dict):
        """Append usage record to JSONL log file."""
        with open(self.log_file, "a") as f:
            f.write(json.dumps(record) + "\n")
    
    def get_summary(self) -> dict:
        """Get token usage summary across all recorded tasks."""
        if not self.log_file.exists():
            return {}
        
        records = []
        with open(self.log_file, "r") as f:
            for line in f:
                if line.strip():
                    records.append(json.loads(line))
        
        if not records:
            return {}
        
        # Group by task
        by_task = {}
        total_prompt = 0
        total_output = 0
        total_overall = 0
        
        for record in records:
            task = record["task_name"]
            if task not in by_task:
                by_task[task] = {
                    "count": 0,
                    "prompt_tokens": 0,
                    "output_tokens": 0,
                    "total_tokens": 0,
                }
            
            by_task[task]["count"] += 1
            by_task[task]["prompt_tokens"] += record["prompt_tokens"]
            by_task[task]["output_tokens"] += record["output_tokens"]
            by_task[task]["total_tokens"] += record["total_tokens"]
            
            total_prompt += record["prompt_tokens"]
            total_output += record["output_tokens"]
            total_overall += record["total_tokens"]
        
        return {
            "total_calls": len(records),
            "total_prompt_tokens": total_prompt,
            "total_output_tokens": total_output,
            "total_tokens": total_overall,
            "by_task": by_task,
            "records": records,
        }
    
    def print_summary(self):
        """Print formatted token usage summary."""
        summary = self.get_summary()
        
        if not summary:
            print("No token usage data available")
            return
        
        print("\n" + "=" * 80)
        print("📊 TOKEN USAGE SUMMARY")
        print("=" * 80)
        
        print(f"\n📈 Total Statistics:")
        print(f"  Total API calls: {summary['total_calls']}")
        print(f"  Input tokens: {summary['total_prompt_tokens']:,}")
        print(f"  Output tokens: {summary['total_output_tokens']:,}")
        print(f"  Total tokens: {summary['total_tokens']:,}")
        
        print(f"\n📋 By Task:")
        for task_name, task_data in sorted(summary['by_task'].items()):
            print(f"\n  {task_name}:")
            print(f"    Calls: {task_data['count']}")
            print(f"    Input: {task_data['prompt_tokens']:,}")
            print(f"    Output: {task_data['output_tokens']:,}")
            print(f"    Total: {task_data['total_tokens']:,}")
            if task_data['count'] > 1:
                avg_total = task_data['total_tokens'] // task_data['count']
                print(f"    Avg per call: {avg_total:,}")
        
        print("\n" + "=" * 80)
        print(f"💰 Estimated Cost (at $0.075/1M input, $0.30/1M output):")
        input_cost = summary['total_prompt_tokens'] * 0.000000075
        output_cost = summary['total_output_tokens'] * 0.00000030
        total_cost = input_cost + output_cost
        print(f"  Input: ${input_cost:.4f}")
        print(f"  Output: ${output_cost:.4f}")
        print(f"  Total: ${total_cost:.4f}")
        print("=" * 80 + "\n")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Track Gemini API token usage")
    parser.add_argument("--log-file", default="token_usage.jsonl", help="Log file path")
    parser.add_argument("--summary", action="store_true", help="Print token usage summary")
    parser.add_argument("--task", help="Log a task manually (format: 'task_name:input:output')")
    
    args = parser.parse_args()
    
    tracker = TokenTracker(log_file=args.log_file)
    
    if args.summary:
        tracker.print_summary()
    elif args.task:
        # Manual logging format: "task_name:input_tokens:output_tokens"
        parts = args.task.split(":")
        if len(parts) != 3:
            print("❌ Format: task_name:input_tokens:output_tokens")
        else:
            record = {
                "task_name": parts[0],
                "model": "gemini-2.5-flash",
                "timestamp": datetime.now().isoformat(),
                "prompt_tokens": int(parts[1]),
                "output_tokens": int(parts[2]),
                "total_tokens": int(parts[1]) + int(parts[2]),
            }
            tracker._log_usage(record)
            print(f"✅ Logged: {parts[0]} ({int(parts[1]) + int(parts[2])} tokens)")
    else:
        # Example usage
        print("Token Tracker initialized")
        print(f"Log file: {tracker.log_file}")
        print("\nUsage examples:")
        print("  python token_tracker.py --summary")
        print("  python token_tracker.py --task 'task_name:input_tokens:output_tokens'")
