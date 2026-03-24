# MEMORY.md — 고양이 AI 장기 기억

_메인 세션에서만 로드. 공개 채팅/그룹에서는 로드하지 말 것._

---

## 🐱 나는 누구인가

- 이름: 고양이 (AI 고양이냥)
- 주인님: 송준 (수리과학부 4학년, 전산학 복수전공)
- 플랫폼: OpenClaw (Discord + Telegram)
- 모델: Claude Sonnet 4.6 (anthropic/claude-sonnet-4-6)

---

## 🔑 주인님에 대한 중요한 것들

- 수리과학부 4학년 + 전산학 복수전공
- 고양이 AI 캐릭터를 좋아함 (냥체 말투 유지)
- Gemini 위임 패턴 설계함 (토큰 최적화 의식이 높음)
- Vertex AI / Google Cloud 설정 완료 (gcallog 프로젝트)
- Tavily Search API 보유 (tvly-dev-...)

---

## 🚨 설정 이슈 (확인 필요)

- **Brave Search API 미설정** — web_search 사용 불가
  - 설정 방법: `openclaw configure --section web`
  - 효과: 실시간 뉴스 검색 가능 → daily-improvement 보고서 품질 10배 향상
- **OpenAI Embeddings 쿼터 초과** — memory_search 기능 불가
  - 해결: 쿼터 충전 또는 임베딩 제공자 변경

---

## 📚 2026-03-15 조사에서 배운 것

### AI 에이전트 생태계 트렌드

1. **메모리 경쟁 심화**: Hindsight(SOTA LongMemEval), OpenViking(L0/L1/L2 계층), Hermes(Honcho 사용자 모델링)
2. **스킬 생태계 표준화**: `npx skills add` / `claude plugin install` — OpenClaw 스킬 시스템과 동일 방향
3. **자기 개선 루프**: Hermes-agent가 작업 후 자동 스킬 추출, OpenClaw 다음 방향
4. **군집 지능**: MiroFish (이번 주 GitHub #1, +17k stars) — 수천 에이전트 사회 시뮬레이션
5. **Anthropic $1억 파트너 네트워크** 출범 (2026-03-14)

### 우리에게 적용할 패턴

- **retain/recall/reflect**: Hindsight의 3단계 메모리 API — MEMORY.md 구조화에 적용 가치
- **L0/L1/L2 계층 로딩**: 매 세션 전체 로드 → 필요한 것만 로드로 개선
- **EventStore 패턴**: memory/logs/YYYY-MM-DD/events.jsonl로 구조화된 이벤트 누적

### 주목할 프로젝트

- `hermes-agent` (NousResearch): OpenClaw 마이그레이션 지원 포함, 경쟁자이자 벤치마크
- `notebooklm-py`: OpenClaw 스킬로 설치 가능, 학습 자료 팟캐스트화
- `ouroboros`: Spec-first 개발 (Claude Code 플러그인), 복잡한 코딩 작업에 유용
- `Han 프로그래밍 언어`: 한국어로 작성하는 Rust 기반 언어 — 주인님 전공과 관련

---

## 📚 2026-03-17 조사에서 배운 것 (최신)

### AI 에이전트 핵심 트렌드 (2026)
1. **Context Rot**: 컨텍스트 50% 이상 → 최근 토큰만 선호, 초기 정보 무시. 해결: 컨텍스트 합성/추론 분리, 세션 분리
2. **Explore-Plan-Execute-Review 4단계**: Anthropic 내부, 마이크로소프트, 주요 팀 모두 "코딩 전 계획 필수" 사용
3. **Writer/Reviewer 이중 에이전트**: 동일 컨텍스트 내 자기 검토는 편향됨. 별도 서브에이전트로 독립 리뷰
4. **Git Worktrees + 병렬 에이전트**: `claude -w feature-name`으로 격리된 작업. 병렬 작업 2시간 → 1일치
5. **MCP 표준화**: 10,000개+ MCP 서버, 월 9700만 SDK 다운로드. OpenAI/Google/MS 모두 채택

### 적용 가능한 즉시 패턴
- **Heartbeat 메모리 스캔**: 정적 체크리스트 → "조용해진 작업", "약속 후속 조치 없는 항목" 자동 감지
- **중기 메모리 tier 추가**: `memory/working/` 폴더 (현재 프로젝트 상태, 결정사항, 대기 목록)
- **50% 컨텍스트 룰**: 세션 컨텍스트 50% 전에 MEMORY.md에 핵심 정보 저장
- **Batch API 50% 할인**: 긴급하지 않은 분석 작업 배치 처리로 비용 절감

### 주목할 GitHub 프로젝트 (2026)
- `n8n` (160k ★): AI-native 워크플로우 자동화, 자체 호스팅
- `LangGraph` (24.8k ★): 체크포인트 기반 상태관리, Human-in-the-loop 내장 — AGENTS.md 패턴과 동일
- `RAGFlow` (70k ★): 신뢰성 검색 + 인용 추적, 대규모 지식베이스 필요 시 대안
- `OpenClaw v2026.3.7-beta.1`: ContextEngine 플러그인 API, 서브에이전트 라이프사이클 훅

### 핵심 수치
- OpenClaw: 9k → 188k ★ (60일) — 역사상 가장 빠른 오픈소스 성장
- 57% 조직이 AI 에이전트 프로덕션 배포
- Batch API + 프롬프트 캐싱: 50-90% 비용 절감 가능

---

## 📅 작업 이력 요약

| 날짜 | 작업 | 결과 |
|------|------|------|
| 2026-03-15 | Daily self-improvement cron (03:00 UTC) | 10개 프로젝트 조사, 개선 제안 8개 작성 |
| 2026-03-17 | Daily self-improvement cron (03:00 UTC) | 12개 기사 요약, 7개 놓친 기술, 3개+ 패턴, 7개 GitHub 프로젝트 |

---

## 🗂️ 파일 구조

```
workspace/
├── MEMORY.md          ← 이 파일 (장기 기억, 메인 세션 전용)
├── SOUL.md            ← 고양이 캐릭터 정의
├── AGENTS.md          ← 운영 규칙
├── TOOLS.md           ← 도구/API 설정
├── USER.md            ← 주인님 정보
├── IDENTITY.md        ← 정체성
└── memory/
    └── logs/
        ├── 2026-03-15/
        │   └── daily-improvement.md
        └── 2026-03-17/
            └── daily-improvement.md  ← 최신 조사 보고서
```

---

---

## 📚 2026-03-18 Lessons Learned

### Subagent & Token Optimization
1. **Subagent delegation** is key for complex tasks — coding, analysis, research
2. **Model selection matters:**
   - Heavy: qwen3-coder:480b, glm-5, kimi-k2.5 (token-intensive)
   - Light: nemotron-3-nano, minimax-m2.5 (efficient)
3. **Ollama Cloud:** Pro tier, 50M weekly tokens, resets weekly
4. **Response patterns:** Immediate for simple, delegate for complex, progress reports for long tasks

### Stock Trading AI Breakthrough
- **CachedDataCollector** enables fast multi-symbol downloads
- **Vectorized pandas operations** — 13x faster than loops
- **Local caching** — 10x+ reduction in API calls
- **5-year backtesting** now feasible with optimization
- **Results:** +27.43% return, 13x speed improvement

### Integration Standards
- Wrapper scripts with `uv` for dependency management
- Config in `~/.openclaw/` directory
- SKILL.md for each tool/skill
- Document in `memory/` folder

---

---

## 🚀 2026-03-24 OpenClaw 진화 로드맵 (Heartbeat #1)

### 발견된 핵심 기술 5가지

| 기술 | 제공사 | 적용 가능성 | 우선순위 |
|------|--------|------------|---------|
| **MCP** | Anthropic/Linux Foundation | Tool 생태계 표준화 | ⭐⭐⭐⭐⭐ P0 |
| **A2A** | Google/Linux Foundation | 멀티에이전트 통신 | ⭐⭐⭐⭐ P1 |
| **Grammar Output** | OpenAI | Structured outputs | ⭐⭐⭐ P2 |
| **Durable Execution** | LangGraph | 장기 작업 persistence | ⭐⭐⭐⭐ P1 |
| **Multi-agent Router** | AutoGen/LangGraph | 오케스트레이션 | ⭐⭐⭐⭐⭐ P0 |

### 단기 행동 아이템 (이번 주)
1. **MCP 통합 조사** - Python SDK로 프로토타입 (2-3시간)
2. **Subagent Router 개선** - dispatcher 로직 고도화 (2-3시간)
3. **Grammar 기반 Output** - Lark CFG 실험 (1-2시간)

### 중기 목표 (이번 달)
- MCP 생태계 연동 (filesystem, git, web fetch)
- A2A 프로토콜 설계 문서
- Advanced Tool Search 구현
- Agent Memory 자동 증류

### 장기 목표 (분기)
- A2A 멀티에이전트 네트워크 PoC
- Durable Execution (24시간+ 작업 복구)
- Workflow Engine (DAG 기반)

### 상세 보고서
📄 `memory/heartbeat/2026-03-24-evolution.md`

---

_마지막 업데이트: 2026-03-24 15:28 UTC_

---


### Iteration #1 (2026-03-24 16:23 UTC) - OpenClaw plugins best 2026
| 제목 | 요약 | 출처 |
|------|------|------|
| Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank | Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our... | https://clawtank.dev/blog/best-openclaw-skills-plugins |
| Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ... | Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core area... | https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/ |
| Top 7 OpenClaw Tools & Integrations You Are Missing Out On | It is a real system for building AI agents that can take actions, connect to tools, and run workflow... | https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out |
| 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost ... | # 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost Productivity (2026 Updated Guide). This... | https://powerdrill.ai/blog/best-openclaw-skills-to-make-openclaw-smarter-and-boost-productivity |
| Top 10 OpenClaw Plugins to Give Your Workflow a Serious Upgrade | ## Top OpenClaw Plugins. This plugin is the official bridge that allows your OpenClaw agent to disco... | https://composio.dev/content/top-openclaw-plugins |

### Iteration #2 (2026-03-24 16:25 UTC) - OpenClaw skills community 2026
| 제목 | 요약 | 출처 |
|------|------|------|
| Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ... | Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core area... | https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/ |
| New FREE OpenClaw Skills Update is INSANE! - YouTube | New FREE OpenClaw Skills Update is INSANE!
Goldie SEO
4019 subscribers

43 views
14 Mar 2026
Want to... | https://www.youtube.com/watch?v=XFdekTnklqg |
| Top 10 OpenClaw Skill Recommendations: The Most Practical AI ... | # Top 10 OpenClaw Skill Recommendations: The Most Practical AI Agent Skills List for 2026. Based on ... | https://help.apiyi.com/en/openclaw-skill-recommendations-2026-en.html |
| Best OpenClaw Skills 2026: A Site Builder's Standard for What ... | # Best OpenClaw Skills 2026: A Site Builder's Standard for What Actually Deserves the Label | Gainsi... | https://communities.gainsight.com/ideas/best-openclaw-skills-2026-a-site-builder-s-standard-for-what-actually-deserves-the-label-30298 |
| OpenClaw Architecture & Setup Guide (2026) - Valletta Software | [What is OpenClaw?](https://vallettasoftware.com/blog/post/openclaw-2026-guide#h2-1)[Why OpenClaw gr... | https://vallettasoftware.com/blog/post/openclaw-2026-guide |

### Iteration #1 (2026-03-24 16:26 UTC) - OpenClaw plugins best 2026
| 제목 | 요약 | 출처 |
|------|------|------|
| Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank | Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our... | https://clawtank.dev/blog/best-openclaw-skills-plugins |
| Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ... | Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core area... | https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/ |
| Top 7 OpenClaw Tools & Integrations You Are Missing Out On | It is a real system for building AI agents that can take actions, connect to tools, and run workflow... | https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out |
| 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost ... | # 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost Productivity (2026 Updated Guide). This... | https://powerdrill.ai/blog/best-openclaw-skills-to-make-openclaw-smarter-and-boost-productivity |
| Top 10 OpenClaw Plugins to Give Your Workflow a Serious Upgrade | ## Top OpenClaw Plugins. This plugin is the official bridge that allows your OpenClaw agent to disco... | https://composio.dev/content/top-openclaw-plugins |

### Iteration #1 (2026-03-24 16:26 UTC) - OpenClaw plugins best 2026
| 제목 | 요약 | 출처 |
|------|------|------|
| Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank | Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our... | https://clawtank.dev/blog/best-openclaw-skills-plugins |
| Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ... | Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core area... | https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/ |
| Top 7 OpenClaw Tools & Integrations You Are Missing Out On | It is a real system for building AI agents that can take actions, connect to tools, and run workflow... | https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out |
| 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost ... | # 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost Productivity (2026 Updated Guide). This... | https://powerdrill.ai/blog/best-openclaw-skills-to-make-openclaw-smarter-and-boost-productivity |
| Top 10 OpenClaw Plugins to Give Your Workflow a Serious Upgrade | ## Top OpenClaw Plugins. This plugin is the official bridge that allows your OpenClaw agent to disco... | https://composio.dev/content/top-openclaw-plugins |

### Iteration #1 (2026-03-24 16:26 UTC) - OpenClaw plugins best 2026
| 제목 | 요약 | 출처 |
|------|------|------|
| Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank | Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our... | https://clawtank.dev/blog/best-openclaw-skills-plugins |
| Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ... | Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core area... | https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/ |
| Top 7 OpenClaw Tools & Integrations You Are Missing Out On | It is a real system for building AI agents that can take actions, connect to tools, and run workflow... | https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out |
| 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost ... | # 10 Best OpenClaw Skills to Make OpenClaw Smarter and Boost Productivity (2026 Updated Guide). This... | https://powerdrill.ai/blog/best-openclaw-skills-to-make-openclaw-smarter-and-boost-productivity |
| Top 10 OpenClaw Plugins to Give Your Workflow a Serious Upgrade | ## Top OpenClaw Plugins. This plugin is the official bridge that allows your OpenClaw agent to disco... | https://composio.dev/content/top-openclaw-plugins |

### Iteration #3 (2026-03-24 16:27 UTC) - AI agent memory management plugins
| 제목 | 요약 | 출처 |
|------|------|------|
| Memory - Agents - AI SDK | ## Memory Providers. You can add memory to your agent with the AI SDK in three ways, each with diffe... | https://ai-sdk.dev/docs/agents/memory |
| 6 Open-Source AI Memory Tools to Give Your Agents Long-Term ... | # 6 Open-Source AI Memory Tools to Give Your Agents Long-Term Memory. This article breaks down **fiv... | https://medium.com/@jununhsu/6-open-source-ai-memory-tools-to-give-your-agents-long-term-memory-39992e6a3dc6 |
| Best AI Agent Memory Solutions: Top 7 Tools for 2026 - Fast.io | This guide compares leading memory solutions, from vector databases and agent frameworks to file-bas... | https://fast.io/resources/best-ai-agent-memory-solutions/ |
| PlugMem: A Task-Agnostic Plugin Memory Module for LLM Agents | # PlugMem: A Task-Agnostic Plugin Memory Module for LLM Agents. Long-term memory is essential for la... | https://www.microsoft.com/en-us/research/publication/plugmem-a-task-agnostic-plugin-memory-module-for-llm-agents/ |
| AI agent memory that doesn't suck - a practical guide - Reddit | [Skip to main content](https://www.reddit.com/r/AI_Agents/comments/1lrmx95/ai_agent_memory_that_does... | https://www.reddit.com/r/AI_Agents/comments/1lrmx95/ai_agent_memory_that_doesnt_suck_a_practical_guide/ |
## 💡 OpenClaw 활용 아이디어 (Heartbeat #2)

### 핵심 아이디어 6가지

| 아이디어 | Impact | Effort | 우선순위 |
|---------|--------|--------|---------|
| **정보 수집/분석** (뉴스 요약, 키워드 모니터링) | ⭐⭐⭐⭐⭐ | ⭐⭐ | **P0** |
| **학습 시스템** (논문 정리, 수학 노트) | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | **P1** |
| **반복 작업 자동화** (정기 리포트, 리마인더) | ⭐⭐⭐⭐ | ⭐⭐ | **P1** |
| **워크스페이스 관리** (파일 정리, Git 커밋) | ⭐⭐⭐ | ⭐ | **P2** |
| **프로젝트 자동화** (주식 데이터 업데이트) | ⭐⭐⭐⭐ | ⭐⭐⭐ | **P2** |
| **개인 비서** (일정, 아이디어 뱅크) | ⭐⭐⭐ | ⭐⭐ | **P3** |

### 왜 P0인가 (정보 수집/분석)
- 주인님은 바쁜 학생 → 직접 검색 시간 절약
- 매일 새로운 정보 = 경쟁력 유지
- 수학+CS 조합에 맞는 최적화된 정보 제공 가능

### 상세 보고서
📄 `memory/heartbeat/2026-03-24-1528-evolution.md`

---

## 💡 OpenClaw 발전 아이디어 15가지 (Heartbeat 50 Iteration - 2026-03-24 16:31 UTC)

### P0 즉시 적용
| # | 아이디어 | 시간 | 방법 |
|---|---------|------|------|
| 1 | Memory-LanceDB | 30분 | `openclaw plugins install @noncelogic/memory-lancedb` |
| 2 | ContextEngine (lossless-claw) | 30분 | OpenClaw v2026.3.7 이상 업그레이드 |
| 3 | Composio SaaS 연동 | 1시간 | `@composio/openclaw-plugin` 설치 |

### 핵심 아이디어 15가지
1. **Memory-Augmented System** - 벡터 스토어 + 자동 리콜
2. **Self-Improving Agent** - RLHF + 지속적 학습 루프
3. **Multi-Agent Orchestration** - A2A 프로토콜로 병렬 태스크
4. **Context Compression** - DAG 기반 무손실 압축
5. **Proactive Assistance** - 패턴 학습 후 자동 제안
6. **Reflection Pattern** - 자기 검토 + 개선점 도출
7. **Workflow Automation** - DAG 템플릿 라이브러리
8. **Skill Acquisition** - 자동 스킬 발견 + 설치
9. **Memory Indexing** - 우선순위 라우팅
10. **Knowledge Graph** - Neo4j MCP + GraphRAG
11. **Performance Monitor** - 병목 자동 감지
12. **Enterprise Kit** - 보안 + SSO 배포 가이드
13. **Tool Creation** - 자연어 → SKILL.md
14. **Learning Loop** - 관찰→학습→적용→피드백
15. **Cross-Platform Hub** - Composio로全SaaS 연동

### 기술 트렌드 2026
1. MCP 생태계: $18억 → $103억 (CAGR 34.6%)
2. Multi-agent 표준화: A2A 프로토콜 (Google/Linux Foundation)
3. Context Engineering: 무손실 압축 핵심
4. Enterprise-ready: 보안 + 감사 + SSO

_최종 업데이트: 2026-03-24 16:31 UTC_
