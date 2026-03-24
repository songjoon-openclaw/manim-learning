#!/usr/bin/env python3
"""
Heartbeat 50 iteration - 빠르게 모든 결과 수집
2분 대기 없이 바로 완료
"""
import sys
import json
import time
from datetime import datetime

sys.path.insert(0, '/home/node/.openclaw/workspace/.venv/lib/python3.11/site-packages')
from tavily import TavilyClient

TAVILY_API_KEY = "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"

SEARCH_KEYWORDS = [
    "OpenClaw plugins best 2026",
    "OpenClaw skills community 2026",
    "AI agent memory management plugins",
    "OpenClaw automation workflows",
    "AI agent self-improvement patterns",
    "AI agent plugin ecosystem 2026",
    "Claude Code extensions marketplace",
    "OpenAI agents SDK best practices",
    "AI agent memory architectures 2026",
    "Multi-agent orchestration frameworks",
    "AI agent persistent memory solutions",
    "Agent skill management systems",
    "AI agent learning from feedback",
    "OpenClaw vs Claude Code comparison",
    "AI agent productivity tools 2026",
    "Memory-augmented AI agents",
    "AI agent performance monitoring",
    "OpenClaw community plugins github",
    "AI agent training from interactions",
    "Agent learning without forgetting",
    "AI agent knowledge distillation",
    "OpenClaw skill marketplace",
    "AI agent proactive assistance",
    "Agent memory indexing strategies",
    "AI agent habit learning",
    "OpenClaw automation scripts",
    "AI agent personalization frameworks",
    "Agent skill acquisition automation",
    "AI agent reflection patterns",
    "OpenClaw integration capabilities",
    "AI agent continuous improvement",
    "Agent memory prioritization",
    "AI agent adaptive behavior",
    "OpenClaw extended features",
    "AI agent metacognitive learning",
    "Agent experience accumulation",
    "AI agent goal-directed learning",
    "OpenClaw advanced configurations",
    "AI agent self-optimization techniques",
    "Agent behavioral pattern learning",
    "AI agent incremental skill learning",
    "OpenClaw performance tuning",
    "AI agent autonomous improvement",
    "Agent knowledge graph integration",
    "AI agent skill library ecosystem",
    "OpenClaw multi-node deployment",
    "AI agent context compression",
    "Agent workflow optimization",
    "AI agent tool creation",
    "OpenClaw enterprise features",
]

def main():
    total = 50
    results_dir = "/home/node/.openclaw/workspace/memory/heartbeat_results"
    
    client = TavilyClient(api_key=TAVILY_API_KEY)
    all_ideas = []
    all_keywords = []
    
    print(f"🚀 Starting {total} rapid iterations (no delay)")
    start_time = time.time()
    
    for i in range(1, total + 1):
        keyword = SEARCH_KEYWORDS[i - 1] if i <= len(SEARCH_KEYWORDS) else SEARCH_KEYWORDS[-1]
        ts = datetime.utcnow().strftime("%H:%M:%S")
        print(f"[{ts}] {i}/50: {keyword[:40]}...")
        
        try:
            result = client.search(query=keyword, count=5)
            
            # 결과 저장
            result_file = f"{results_dir}/rapid_{i:03d}.json"
            with open(result_file, 'w') as f:
                json.dump({
                    'iteration': i,
                    'keyword': keyword,
                    'timestamp': ts,
                    'result': result
                }, f, indent=2, ensure_ascii=False)
            
            # 아이디어 수집
            all_keywords.append(keyword)
            for item in result.get('results', [])[:3]:
                all_ideas.append({
                    'iteration': i,
                    'keyword': keyword,
                    'title': item.get('title', ''),
                    'snippet': item.get('content', ''),
                    'url': item.get('url', '')
                })
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        # rate limit 방지를 위한 짧은 대기
        if i % 10 == 0:
            time.sleep(1)
    
    elapsed = time.time() - start_time
    
    # 최종 요약
    summary = {
        'total_iterations': total,
        'elapsed_seconds': elapsed,
        'total_ideas': len(all_ideas),
        'keywords_used': all_keywords,
        'all_ideas': all_ideas
    }
    
    with open(f"{results_dir}/rapid_summary.json", 'w') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Completed {total} iterations in {elapsed:.1f} seconds!")
    print(f"📊 Collected {len(all_ideas)} ideas")
    print(f"📁 Results saved to {results_dir}/rapid_summary.json")

if __name__ == "__main__":
    main()
