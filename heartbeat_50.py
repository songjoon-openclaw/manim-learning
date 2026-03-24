#!/usr/bin/env python3
"""
Heartbeat 50 iteration - OpenClaw 시스템 발전 방향 조사
Tavily API 사용, 2분 간격
"""
import os
import sys
import json
import time
from datetime import datetime

# Add venv to path
sys.path.insert(0, '/home/node/.openclaw/workspace/.venv/lib/python3.11/site-packages')

from tavily import TavilyClient

# Tavily API Key
TAVILY_API_KEY = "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"

# 검색 키워드들 (iteration 1-50)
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
    "Agent memory consolidation techniques",
    "AI agent self-correction patterns",
    "OpenClaw plugin development guide",
    "AI agent context window optimization",
    "Agent workflow automation best practices",
    "AI agent tool integration patterns",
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
]

def tavily_search(query, count=5):
    """Tavily API로 검색"""
    client = TavilyClient(api_key=TAVILY_API_KEY)
    try:
        result = client.search(
            query=query,
            count=count,
            include_answer="advanced",
            include_raw_content=False
        )
        return result
    except Exception as e:
        return {"error": str(e), "query": query}

def update_learnings(iteration, keyword, result):
    """LEARNINGS.md 업데이트"""
    learnings_path = "/home/node/.openclaw/workspace/.learnings/LEARNINGS.md"
    
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    
    # 결과에서 핵심 인사이트 추출
    insights = []
    if "error" in result:
        insights = [f"검색 에러: {result['error']}"]
    else:
        for item in result.get("results", [])[:3]:
            title = item.get("title", "N/A")
            snippet = item.get("content", "")[:200]
            url = item.get("url", "")
            insights.append(f"- **{title}**: {snippet}... <{url}>")
    
    content = f"""
### {timestamp} - Heartbeat iteration #{iteration}
- **검색 키워드**: "{keyword}"
- **인사이트**:
{chr(10).join(insights)}
"""
    
    # 기존 LEARNINGS.md 읽기
    try:
        with open(learnings_path, 'r') as f:
            existing = f.read()
    except:
        existing = "# LEARNINGS.md - 학습 기록\n\n## 학습 항목\n"
    
    # 기존 "## 학습 항목" 다음에 추가
    new_content = existing + content
    
    with open(learnings_path, 'w') as f:
        f.write(new_content)
    
    return insights

def update_heartbeat_state(iteration, keyword, result):
    """heartbeat-state.md 업데이트"""
    state_path = "/home/node/.openclaw/workspace/heartbeat-state.md"
    
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    
    # 결과 요약
    if "error" in result:
        summary = f"에러: {result['error']}"
        insight_count = 0
    else:
        summary = result.get("answer", "")[:300] if result.get("answer") else ""
        if not summary:
            summary = "; ".join([r.get("title", "") for r in result.get("results", [])[:3]])
        insight_count = len(result.get("results", []))
    
    new_entry = f"""
## Iteration #{iteration} ({timestamp})
- **키워드**: {keyword}
- **결과 수**: {insight_count}개
- **요약**: {summary[:200]}
"""
    
    try:
        with open(state_path, 'r') as f:
            existing = f.read()
    except:
        existing = "# Heartbeat State\n\n"
    
    # "## 통계" 앞에 추가
    if "## 통계" in existing:
        parts = existing.split("## 통계")
        new_state = parts[0] + new_entry + "\n## 통계" + parts[1]
    else:
        new_state = existing + new_entry
    
    with open(state_path, 'w') as f:
        f.write(new_state)

def append_to_memory(iteration, keyword, result):
    """MEMORY.md에 추가 (최신 아이디어 섹션)"""
    memory_path = "/home/node/.openclaw/workspace/MEMORY.md"
    
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    
    # 새 아이디어 수집
    new_ideas = []
    if "error" not in result:
        for item in result.get("results", [])[:5]:
            title = item.get("title", "")
            snippet = item.get("content", "")[:300]
            url = item.get("url", "")
            if title and snippet:
                new_ideas.append(f"| {title} | {snippet[:100]}... | {url} |")
    
    if new_ideas:
        idea_content = f"""
### Iteration #{iteration} ({timestamp}) - {keyword}
| 제목 | 요약 | 출처 |
|------|------|------|
{chr(10).join(new_ideas)}
"""
        
        try:
            with open(memory_path, 'r') as f:
                existing = f.read()
        except:
            existing = "# MEMORY.md\n\n"
        
        # "## 💡 OpenClaw 활용 아이디어" 앞에 추가
        marker = "## 💡 OpenClaw 활용 아이디어"
        if marker in existing:
            parts = existing.split(marker)
            new_memory = parts[0] + idea_content + marker + parts[1]
        else:
            new_memory = existing + idea_content
        
        with open(memory_path, 'w') as f:
            f.write(new_memory)
        
        return len(new_ideas)
    return 0

def main():
    total_iterations = 50
    delay_seconds = 120  # 2분
    
    print(f"🚀 Heartbeat {total_iterations} iteration 시작!")
    print(f"⏱️  각 iteration마다 {delay_seconds}초 간격")
    print(f"🔍 Tavily API 사용")
    print("=" * 60)
    
    for i in range(1, total_iterations + 1):
        iteration = i
        keyword = SEARCH_KEYWORDS[i - 1] if i <= len(SEARCH_KEYWORDS) else SEARCH_KEYWORDS[-1]
        
        timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
        print(f"\n[{timestamp}] Iteration #{iteration}/50: '{keyword}'")
        
        # Tavily 검색
        result = tavily_search(keyword, count=5)
        
        if "error" in result:
            print(f"  ❌ 에러: {result['error']}")
        else:
            answer = result.get("answer", "")
            results_count = len(result.get("results", []))
            print(f"  ✅ 결과: {results_count}개")
            if answer:
                print(f"  💡 요약: {answer[:150]}...")
            else:
                titles = [r.get("title", "") for r in result.get("results", [])[:3]]
                print(f"  📰 주요: {', '.join(titles)}")
        
        # 파일 업데이트
        update_learnings(iteration, keyword, result)
        update_heartbeat_state(iteration, keyword, result)
        ideas_added = append_to_memory(iteration, keyword, result)
        
        print(f"  📝 LEARNINGS.md 업데이트 완료")
        print(f"  📝 heartbeat-state.md 업데이트 완료")
        if ideas_added > 0:
            print(f"  📝 MEMORY.md에 {ideas_added}개 아이디어 추가")
        
        # 마지막 iteration이 아니면 대기
        if i < total_iterations:
            print(f"  ⏳ {delay_seconds}초 후 다음 iteration...")
            time.sleep(delay_seconds)
    
    print("\n" + "=" * 60)
    print(f"🎉 Heartbeat {total_iterations} iteration 완료!")
    print(f"📊 모든 결과가 LEARNINGS.md, heartbeat-state.md, MEMORY.md에 저장됨")

if __name__ == "__main__":
    main()
