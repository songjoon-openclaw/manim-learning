#!/usr/bin/env python3
"""
Ollama Cloud Real-time Token Usage Tracker
Provides accurate usage tracking and alerts
"""

import json
import time
import os
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Optional
import psutil


class OllamaUsageTracker:
    """Real-time Ollama Cloud usage tracker"""
    
    # Ollama Cloud pricing and limits (estimated)
    TIERS = {
        'free': {
            'daily_tokens': 1_000_000,
            'weekly_tokens': 5_000_000,
            'concurrent_models': 1,
            'cost_per_1m_tokens': 0
        },
        'pro': {
            'daily_tokens': 10_000_000,
            'weekly_tokens': 50_000_000,
            'concurrent_models': 3,
            'cost_per_1m_tokens': 0  # Included in $20/month
        },
        'max': {
            'daily_tokens': 50_000_000,
            'weekly_tokens': 250_000_000,
            'concurrent_models': 10,
            'cost_per_1m_tokens': 0  # Included in $100/month
        }
    }
    
    # Token consumption rates (estimated per request)
    MODEL_RATES = {
        'ollama-cloud/nemotron-3-nano': {'input': 500, 'output': 1000},
        'ollama-cloud/minimax-m2.5': {'input': 1000, 'output': 2000},
        'ollama-cloud/devstral-2': {'input': 1500, 'output': 3000},
        'ollama-cloud/qwen3.5': {'input': 2000, 'output': 4000},
        'ollama-cloud/kimi-k2.5': {'input': 2500, 'output': 5000},
        'ollama-cloud/deepseek-v3.2': {'input': 3000, 'output': 6000},
        'ollama-cloud/glm-5': {'input': 3500, 'output': 7000},
        'ollama-cloud/qwen3-coder:480b': {'input': 4000, 'output': 8000},
    }
    
    def __init__(self, tier: str = 'pro'):
        self.tier = tier.lower()
        self.limits = self.TIERS.get(self.tier, self.TIERS['pro'])
        self.usage_file = Path.home() / '.openclaw' / 'data' / 'ollama_realtime_usage.json'
        self.usage_file.parent.mkdir(parents=True, exist_ok=True)
        
        self.session_start = datetime.now()
        self.reset_day = self._get_next_reset_day()
        
        self._load_usage()
    
    def _get_next_reset_day(self) -> datetime:
        """Get next weekly reset day (Sunday)"""
        today = datetime.now()
        # Next Sunday
        days_until_sunday = (6 - today.weekday()) % 7
        if days_until_sunday == 0:
            days_until_sunday = 7  # If today is Sunday, next Sunday is in 7 days
        return today + timedelta(days=days_until_sunday)
    
    def _load_usage(self):
        """Load usage data from file"""
        if self.usage_file.exists():
            try:
                with open(self.usage_file, 'r') as f:
                    data = json.load(f)
                    self.daily_usage = data.get('daily_usage', 0)
                    self.weekly_usage = data.get('weekly_usage', 0)
                    self.model_usage = data.get('model_usage', {})
                    self.last_updated = datetime.fromisoformat(data.get('last_updated', datetime.now().isoformat()))
            except:
                self._reset_usage()
        else:
            self._reset_usage()
    
    def _reset_usage(self):
        """Reset usage counters"""
        self.daily_usage = 0
        self.weekly_usage = 0
        self.model_usage = {}
        self.last_updated = datetime.now()
    
    def _save_usage(self):
        """Save usage data to file"""
        data = {
            'daily_usage': self.daily_usage,
            'weekly_usage': self.weekly_usage,
            'model_usage': self.model_usage,
            'last_updated': datetime.now().isoformat(),
            'tier': self.tier
        }
        with open(self.usage_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def log_request(self, model: str, input_tokens: int = None, output_tokens: int = None):
        """Log a model request"""
        # Estimate tokens if not provided
        if input_tokens is None:
            rates = self.MODEL_RATES.get(model, {'input': 2000, 'output': 4000})
            input_tokens = rates['input']
            output_tokens = rates['output']
        
        total_tokens = input_tokens + output_tokens
        
        # Update counters
        self.daily_usage += total_tokens
        self.weekly_usage += total_tokens
        
        # Update model-specific usage
        if model not in self.model_usage:
            self.model_usage[model] = {'tokens': 0, 'requests': 0}
        self.model_usage[model]['tokens'] += total_tokens
        self.model_usage[model]['requests'] += 1
        
        self._save_usage()
        
        return total_tokens
    
    def get_status(self) -> Dict:
        """Get current usage status"""
        daily_limit = self.limits['daily_tokens']
        weekly_limit = self.limits['weekly_tokens']
        
        daily_pct = (self.daily_usage / daily_limit) * 100 if daily_limit > 0 else 0
        weekly_pct = (self.weekly_usage / weekly_limit) * 100 if weekly_limit > 0 else 0
        
        # Calculate remaining time
        time_to_reset = self.reset_day - datetime.now()
        days_remaining = time_to_reset.days
        hours_remaining = time_to_reset.seconds // 3600
        
        # Estimate depletion
        daily_remaining = daily_limit - self.daily_usage
        weekly_remaining = weekly_limit - self.weekly_usage
        
        return {
            'tier': self.tier,
            'daily_usage': self.daily_usage,
            'daily_limit': daily_limit,
            'daily_remaining': daily_remaining,
            'daily_pct': daily_pct,
            'weekly_usage': self.weekly_usage,
            'weekly_limit': weekly_limit,
            'weekly_remaining': weekly_remaining,
            'weekly_pct': weekly_pct,
            'reset_in_days': days_remaining,
            'reset_in_hours': hours_remaining,
            'model_usage': self.model_usage,
            'status': self._get_status_label(daily_pct, weekly_pct)
        }
    
    def _get_status_label(self, daily_pct: float, weekly_pct: float) -> str:
        """Get status label based on usage"""
        max_pct = max(daily_pct, weekly_pct)
        if max_pct >= 90:
            return 'CRITICAL'
        elif max_pct >= 75:
            return 'HIGH'
        elif max_pct >= 50:
            return 'MODERATE'
        else:
            return 'NORMAL'
    
    def display_status(self):
        """Display formatted status"""
        status = self.get_status()
        
        print("=" * 70)
        print("📊 OLLAMA CLOUD REAL-TIME USAGE")
        print("=" * 70)
        print()
        
        # Tier info
        print(f"💎 Tier: {status['tier'].upper()}")
        print()
        
        # Daily usage
        daily_bar = self._progress_bar(status['daily_pct'])
        print(f"📅 Daily Usage:")
        print(f"   {status['daily_usage']:,} / {status['daily_limit']:,} tokens")
        print(f"   {daily_bar} {status['daily_pct']:.1f}%")
        print(f"   Remaining: {status['daily_remaining']:,} tokens")
        print()
        
        # Weekly usage
        weekly_bar = self._progress_bar(status['weekly_pct'])
        print(f"📆 Weekly Usage:")
        print(f"   {status['weekly_usage']:,} / {status['weekly_limit']:,} tokens")
        print(f"   {weekly_bar} {status['weekly_pct']:.1f}%")
        print(f"   Remaining: {status['weekly_remaining']:,} tokens")
        print()
        
        # Reset info
        print(f"🔄 Reset In: {status['reset_in_days']} days, {status['reset_in_hours']} hours")
        print(f"   (Next: {self.reset_day.strftime('%Y-%m-%d %H:%M')})")
        print()
        
        # Status
        status_emoji = {
            'NORMAL': '🟢',
            'MODERATE': '🟡',
            'HIGH': '🟠',
            'CRITICAL': '🔴'
        }.get(status['status'], '⚪')
        
        print(f"{status_emoji} Status: {status['status']}")
        
        if status['status'] == 'CRITICAL':
            print("   ⚠️  WARNING: Usage is critically high!")
            print("   💡 Switch to lighter models (nemotron, minimax)")
        elif status['status'] == 'HIGH':
            print("   ⚠️  Consider reducing usage")
        
        print()
        
        # Model breakdown
        if status['model_usage']:
            print("🔍 Usage by Model:")
            sorted_models = sorted(
                status['model_usage'].items(),
                key=lambda x: x[1]['tokens'],
                reverse=True
            )
            for model, data in sorted_models[:5]:
                short_name = model.split('/')[-1][:30]
                pct = (data['tokens'] / status['weekly_usage'] * 100) if status['weekly_usage'] > 0 else 0
                print(f"   {short_name:<30} {data['tokens']:>10,} ({pct:>5.1f}%)")
        
        print("=" * 70)
    
    def _progress_bar(self, pct: float, width: int = 30) -> str:
        """Create ASCII progress bar"""
        filled = int(width * pct / 100)
        bar = '█' * filled + '░' * (width - filled)
        return bar
    
    def check_alert(self) -> Optional[str]:
        """Check if alert should be shown"""
        status = self.get_status()
        
        if status['status'] == 'CRITICAL':
            return f"🔴 CRITICAL: {status['weekly_pct']:.1f}% of weekly limit used!"
        elif status['status'] == 'HIGH':
            return f"🟠 HIGH: {status['weekly_pct']:.1f}% of weekly limit used."
        
        return None
    
    def estimate_depletion(self) -> Dict:
        """Estimate when tokens will be depleted"""
        status = self.get_status()
        
        # Calculate daily burn rate (based on session)
        session_duration = (datetime.now() - self.session_start).total_seconds() / 3600  # hours
        if session_duration > 0:
            hourly_rate = self.daily_usage / session_duration
            daily_rate = hourly_rate * 24
        else:
            daily_rate = status['daily_usage']  # Use current day
        
        # Estimate depletion
        if daily_rate > 0:
            days_until_depletion = status['daily_remaining'] / daily_rate
        else:
            days_until_depletion = float('inf')
        
        return {
            'hourly_burn_rate': hourly_rate if session_duration > 0 else 0,
            'daily_burn_rate': daily_rate,
            'days_until_depletion': days_until_depletion,
            'depletion_date': (datetime.now() + timedelta(days=days_until_depletion)).strftime('%Y-%m-%d') if days_until_depletion != float('inf') else 'Never'
        }


def main():
    """Main CLI"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Ollama Cloud Real-time Usage Tracker')
    parser.add_argument('--tier', choices=['free', 'pro', 'max'], default='pro',
                        help='Your Ollama Cloud tier')
    parser.add_argument('--log', nargs=2, metavar=('MODEL', 'TOKENS'),
                        help='Log token usage: MODEL TOTAL_TOKENS')
    parser.add_argument('--estimate', action='store_true',
                        help='Show depletion estimate')
    parser.add_argument('--alert', action='store_true',
                        help='Show only if usage is high')
    parser.add_argument('--json', action='store_true',
                        help='Output as JSON')
    
    args = parser.parse_args()
    
    tracker = OllamaUsageTracker(tier=args.tier)
    
    if args.log:
        model, tokens = args.log
        total = tracker.log_request(model, int(tokens))
        print(f"✅ Logged {total:,} tokens for {model}")
    
    elif args.estimate:
        est = tracker.estimate_depletion()
        print(f"\n📊 Depletion Estimate:")
        print(f"   Hourly burn rate: {est['hourly_burn_rate']:,.0f} tokens/hour")
        print(f"   Daily burn rate: {est['daily_burn_rate']:,.0f} tokens/day")
        print(f"   Days until depletion: {est['days_until_depletion']:.1f}")
        print(f"   Estimated depletion: {est['depletion_date']}")
    
    elif args.alert:
        alert = tracker.check_alert()
        if alert:
            print(alert)
        else:
            print("✅ Usage is normal")
    
    elif args.json:
        import json
        print(json.dumps(tracker.get_status(), indent=2, default=str))
    
    else:
        tracker.display_status()


if __name__ == "__main__":
    main()
