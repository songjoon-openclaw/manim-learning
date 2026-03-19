#!/usr/bin/env python3
"""
Ollama Token Usage Tracker
Tracks token usage for Ollama Cloud API calls
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
from pathlib import Path
from dataclasses import dataclass, asdict


@dataclass
class TokenUsageEntry:
    """Single API call token usage"""
    model: str
    input_tokens: int
    output_tokens: int
    timestamp: str
    cost: float = 0.0
    endpoint: str = ""
    
    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens


class OllamaTokenTracker:
    """Tracks Ollama Cloud token usage and costs"""
    
    # Pricing per model (Ollama Cloud pricing - estimated)
    PRICING = {
        # Cloud models (free tier has limits)
        'ollama-cloud/qwen3-coder:480b': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/deepseek-v3.2': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/qwen3-next:80b': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/glm-5': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/kimi-k2.5': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/qwen3.5': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/minimax-m2.5': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/devstral-2': {'input': 0, 'output': 0, 'desc': 'Free tier'},
        'ollama-cloud/nemotron-3-nano': {'input': 0, 'output': 0, 'desc': 'Free tier'},
    }
    
    def __init__(self, save_path: str = None):
        self.save_path = save_path or os.path.expanduser(
            "~/.openclaw/data/ollama_token_usage.json"
        )
        self.usage_history: List[TokenUsageEntry] = []
        self.session_start = datetime.now().isoformat()
        self._ensure_data_dir()
        self._load_data()
    
    def _ensure_data_dir(self):
        """Ensure data directory exists"""
        Path(self.save_path).parent.mkdir(parents=True, exist_ok=True)
    
    def _load_data(self):
        """Load saved usage data"""
        try:
            if Path(self.save_path).exists():
                with open(self.save_path, 'r') as f:
                    data = json.load(f)
                    self.usage_history = [
                        TokenUsageEntry(**entry) for entry in data.get('history', [])
                    ]
        except Exception as e:
            print(f"Warning: Could not load token usage data: {e}")
    
    def _save_data(self):
        """Save usage data"""
        try:
            data = {
                'history': [asdict(entry) for entry in self.usage_history],
                'last_updated': datetime.now().isoformat()
            }
            with open(self.save_path, 'w') as f:
                json.dump(data, f, indent=2, default=str)
        except Exception as e:
            print(f"Warning: Could not save token usage data: {e}")
    
    def log_usage(self, model: str, input_tokens: int, output_tokens: int,
                  endpoint: str = "") -> TokenUsageEntry:
        """Log a new API call"""
        # Calculate estimated cost
        pricing = self.PRICING.get(model, {'input': 0, 'output': 0})
        cost = (input_tokens * pricing['input'] / 1000000 +
                output_tokens * pricing['output'] / 1000000)
        
        entry = TokenUsageEntry(
            model=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            timestamp=datetime.now().isoformat(),
            cost=cost,
            endpoint=endpoint
        )
        
        self.usage_history.append(entry)
        self._save_data()
        return entry
    
    def get_session_usage(self) -> Dict:
        """Get usage for current session"""
        session_start = datetime.fromisoformat(self.session_start.replace('Z', '+00:00'))
        session_entries = [
            e for e in self.usage_history
            if datetime.fromisoformat(e.timestamp.replace('Z', '+00:00')) >= session_start
        ]
        
        return self._aggregate_usage(session_entries, "Current Session")
    
    def get_today_usage(self) -> Dict:
        """Get usage for today"""
        today = datetime.now().date()
        today_entries = [
            e for e in self.usage_history
            if datetime.fromisoformat(e.timestamp.replace('Z', '+00:00')).date() == today
        ]
        
        return self._aggregate_usage(today_entries, "Today")
    
    def get_week_usage(self) -> Dict:
        """Get usage for past 7 days"""
        week_ago = datetime.now() - timedelta(days=7)
        week_entries = [
            e for e in self.usage_history
            if datetime.fromisoformat(e.timestamp.replace('Z', '+00:00')) >= week_ago
        ]
        
        return self._aggregate_usage(week_entries, "Past 7 Days")
    
    def get_month_usage(self) -> Dict:
        """Get usage for current month"""
        now = datetime.now()
        month_entries = [
            e for e in self.usage_history
            if datetime.fromisoformat(e.timestamp.replace('Z', '+00:00')).month == now.month
            and datetime.fromisoformat(e.timestamp.replace('Z', '+00:00')).year == now.year
        ]
        
        return self._aggregate_usage(month_entries, "This Month")
    
    def get_all_time_usage(self) -> Dict:
        """Get all-time usage"""
        return self._aggregate_usage(self.usage_history, "All Time")
    
    def _aggregate_usage(self, entries: List[TokenUsageEntry], period: str) -> Dict:
        """Aggregate usage statistics"""
        if not entries:
            return {
                'period': period,
                'total_calls': 0,
                'total_input_tokens': 0,
                'total_output_tokens': 0,
                'total_tokens': 0,
                'estimated_cost': 0.0,
                'by_model': {}
            }
        
        total_input = sum(e.input_tokens for e in entries)
        total_output = sum(e.output_tokens for e in entries)
        total_cost = sum(e.cost for e in entries)
        
        # Group by model
        by_model = {}
        for entry in entries:
            model = entry.model
            if model not in by_model:
                by_model[model] = {
                    'calls': 0,
                    'input_tokens': 0,
                    'output_tokens': 0,
                    'total_tokens': 0,
                    'cost': 0.0
                }
            by_model[model]['calls'] += 1
            by_model[model]['input_tokens'] += entry.input_tokens
            by_model[model]['output_tokens'] += entry.output_tokens
            by_model[model]['total_tokens'] += entry.total_tokens
            by_model[model]['cost'] += entry.cost
        
        return {
            'period': period,
            'total_calls': len(entries),
            'total_input_tokens': total_input,
            'total_output_tokens': total_output,
            'total_tokens': total_input + total_output,
            'estimated_cost': total_cost,
            'by_model': by_model
        }
    
    def get_model_breakdown(self) -> Dict:
        """Get usage breakdown by model"""
        return self._aggregate_usage(self.usage_history, "All Models")['by_model']
    
    def estimate_response_tokens(self, prompt: str, model: str = "") -> Dict:
        """Estimate token count for a prompt"""
        # Rough estimation: ~4 characters per token for English
        # For non-English (Korean, Chinese), it's ~1-2 characters per token
        estimated_input = len(prompt) // 3
        estimated_output = estimated_input  # Assume similar output length
        
        return {
            'estimated_input_tokens': estimated_input,
            'estimated_output_tokens': estimated_output,
            'estimated_total': estimated_input + estimated_output
        }
    
    def display_summary(self):
        """Display usage summary"""
        print("\n" + "="*70)
        print("📊 OLLAMA CLOUD TOKEN USAGE SUMMARY")
        print("="*70)
        
        # Session
        session = self.get_session_usage()
        print(f"\n⏱️  Current Session:")
        print(f"   API Calls: {session['total_calls']}")
        print(f"   Input Tokens: {session['total_input_tokens']:,}")
        print(f"   Output Tokens: {session['total_output_tokens']:,}")
        print(f"   Total Tokens: {session['total_tokens']:,}")
        
        # Today
        today = self.get_today_usage()
        print(f"\n📅 Today:")
        print(f"   API Calls: {today['total_calls']}")
        print(f"   Total Tokens: {today['total_tokens']:,}")
        
        # Week
        week = self.get_week_usage()
        print(f"\n📆 Past 7 Days:")
        print(f"   API Calls: {week['total_calls']}")
        print(f"   Total Tokens: {week['total_tokens']:,}")
        
        # Month
        month = self.get_month_usage()
        print(f"\n🗓️  This Month:")
        print(f"   API Calls: {month['total_calls']}")
        print(f"   Total Tokens: {month['total_tokens']:,}")
        
        # Model breakdown
        print(f"\n🔍 By Model:")
        print("-"*70)
        breakdown = self.get_model_breakdown()
        for model, stats in breakdown.items():
            short_name = model.split('/')[-1][:40]
            print(f"   {short_name:<40}")
            print(f"      Calls: {stats['calls']:>5} | Tokens: {stats['total_tokens']:>8,}")
        
        print("\n" + "="*70)
        print("💡 Ollama Cloud Free Tier:")
        print("   - 1 concurrent model")
        print("   - Limited daily usage")
        print("   - Pro ($20/mo): 3 concurrent, 50x usage")
        print("="*70)


def main():
    """Main CLI"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Ollama Cloud Token Usage Tracker",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                    # Show full summary
  %(prog)s --today           # Show today's usage
  %(prog)s --week            # Show past 7 days
  %(prog)s --month           # Show current month
  %(prog)s --session         # Show current session
  %(prog)s --models          # Show model breakdown
  %(prog)s --estimate "Tell me about Python"
        """
    )
    
    parser.add_argument('--today', action='store_true', help="Show today's usage")
    parser.add_argument('--week', action='store_true', help="Show past 7 days")
    parser.add_argument('--month', action='store_true', help="Show this month")
    parser.add_argument('--session', action='store_true', help="Show current session")
    parser.add_argument('--models', action='store_true', help="Show model breakdown")
    parser.add_argument('--estimate', metavar='TEXT', help="Estimate tokens for text")
    parser.add_argument('--log', nargs=3, metavar=('MODEL', 'INPUT', 'OUTPUT'),
                        help="Log token usage: MODEL INPUT_TOKENS OUTPUT_TOKENS")
    
    args = parser.parse_args()
    
    tracker = OllamaTokenTracker()
    
    if args.estimate:
        result = tracker.estimate_response_tokens(args.estimate)
        print(f"\n📝 Token Estimate:")
        print(f"   Text length: {len(args.estimate)} chars")
        print(f"   Estimated input tokens: ~{result['estimated_input_tokens']}")
        print(f"   Estimated output tokens: ~{result['estimated_output_tokens']}")
        print(f"   Estimated total: ~{result['estimated_total']}")
    
    elif args.log:
        model, input_tokens, output_tokens = args.log
        entry = tracker.log_usage(model, int(input_tokens), int(output_tokens))
        print(f"✅ Logged: {entry.model}")
        print(f"   Input: {entry.input_tokens:,} | Output: {entry.output_tokens:,}")
        print(f"   Total: {entry.total_tokens:,}")
    
    elif args.today:
        usage = tracker.get_today_usage()
        print(f"\n📅 Today's Usage:")
        print(f"   Calls: {usage['total_calls']}")
        print(f"   Tokens: {usage['total_tokens']:,}")
        print(f"   By Model: {len(usage['by_model'])}")
    
    elif args.week:
        usage = tracker.get_week_usage()
        print(f"\n📆 Past 7 Days:")
        print(f"   Calls: {usage['total_calls']}")
        print(f"   Tokens: {usage['total_tokens']:,}")
    
    elif args.month:
        usage = tracker.get_month_usage()
        print(f"\n🗓️  This Month:")
        print(f"   Calls: {usage['total_calls']}")
        print(f"   Tokens: {usage['total_tokens']:,}")
    
    elif args.session:
        usage = tracker.get_session_usage()
        print(f"\n⏱️  Current Session:")
        print(f"   Calls: {usage['total_calls']}")
        print(f"   Tokens: {usage['total_tokens']:,}")
    
    elif args.models:
        print(f"\n🔍 Model Breakdown:")
        breakdown = tracker.get_model_breakdown()
        for model, stats in breakdown.items():
            print(f"\n   {model}:")
            print(f"      Calls: {stats['calls']}")
            print(f"      Tokens: {stats['total_tokens']:,}")
            print(f"      Input: {stats['input_tokens']:,}")
            print(f"      Output: {stats['output_tokens']:,}")
    
    else:
        # Show full summary
        tracker.display_summary()


if __name__ == "__main__":
    main()
