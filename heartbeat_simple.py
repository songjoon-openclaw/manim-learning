#!/usr/bin/env python3
"""
Heartbeat 50 iteration - OpenClaw 시스템 발전 방향 조사
각 iteration마다 결과를 파일에 저장하고 2분 대기
"""
import os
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
    delay = 120  # 2분
    
    # 결과 저장 디렉토리
    results_dir = "/home/node/.openclaw/workspace/memory/heartbeat_results"
    os.makedirs(results_dir, exist_ok=True)
    
    # 진행 상태 확인
    state_file = f"{results_dir}/progress.json"
    if os.path.exists(state_file):
        with open(state_file, 'r') as f:
            state = json.load(f)
        start_iter = state.get('last_completed', 0) + 1
    else:
        start_iter = 1
    
    client = TavilyClient(api_key=TAVILY_API_KEY)
    
    for i in range(start_iter, total + 1):
        keyword = SEARCH_KEYWORDS[i - 1] if i <= len(SEARCH_KEYWORDS) else SEARCH_KEYWORDS[-1]
        ts = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
        print(f"[{ts}] Iteration #{i}/50: {keyword}")
        
        try:
            result = client.search(query=keyword, count=5, include_answer="advanced")
            
            # 결과 저장
            result_file = f"{results_dir}/iteration_{i:03d}.json"
            with open(result_file, 'w') as f:
                json.dump({
                    'iteration': i,
                    'keyword': keyword,
                    'timestamp': ts,
                    'result': result
                }, f, indent=2, ensure_ascii=False)
            
            # 진행 상태 저장
            with open(state_file, 'w') as f:
                json.dump({'last_completed': i, 'keyword': keyword, 'timestamp': ts}, f)
            
            # 요약 출력
            if 'error' in result:
                print(f"  ❌ Error: {result['error']}")
            else:
                answer = result.get('answer', '')[:100] if result.get('answer') else ''
                count = len(result.get('results', []))
                print(f"  ✅ {count} results" + (f" - {answer}..." if answer else ""))
            
        except Exception as e:
            print(f"  ❌ Exception: {e}")
            # 에러도 저장
            with open(f"{results_dir}/iteration_{i:03d}_error.json", 'w') as f:
                json.dump({'iteration': i, 'keyword': keyword, 'error': str(e)}, f)
        
        if i < total:
            print(f"  ⏳ Waiting {delay}s...")
            time.sleep(delay)
    
    print(f"\n🎉 Completed {total} iterations!")
    
    # 최종 요약 생성
    generate_summary(results_dir)

def generate_summary(results_dir):
    """모든 결과를 읽어서 최종 요약 생성"""
    summary = {
        'total_iterations': 50,
        'ideas': [],
        'key_insights': []
    }
    
    for i in range(1, 51):
        f = f"{results_dir}/iteration_{i:03d}.json"
        if os.path.exists(f):
            with open(f, 'r') as fp:
                data = json.load(fp)
                result = data.get('result', {})
                
                for item in result.get('results', [])[:3]:
                    summary['ideas'].append({
                        'iteration': i,
                        'keyword': data['keyword'],
                        'title': item.get('title', ''),
                        'snippet': item.get('content', '')[:200],
                        'url': item.get('url', '')
                    })
    
    # 요약 저장
    with open(f"{results_dir}/final_summary.json", 'w') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    
    print(f"📊 Final summary: {len(summary['ideas'])} ideas collected")

if __name__ == "__main__":
    main()
