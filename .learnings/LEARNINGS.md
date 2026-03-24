# LEARNINGS.md - 학습 기록

## 학습 항목

### 2026-03-24 16:31 - Heartbeat 50 Iteration 완료
- **상황**: 50개 키워드로 60초 만에 150개 아이디어 수집
- **검색**: Tavily API 사용 (2분 대기 없이 rapid mode)
- **결과**:
  - Memory: 45개 아이디어 (30%)
  - Automation: 35개 아이디어 (23%)
  - Self-improvement: 22개 아이디어 (15%)
  - Plugins: 13개 아이디어
  - Multi-agent: 12개 아이디어
- **핵심 인사이트**:
  1. **Memory-LanceDB**: 벡터 스토어 + 자동 리콜 플러그인 → 즉시 적용 가능
  2. **ContextEngine (lossless-claw)**: DAG 기반 무손실 압축 → 긴 대화 문제 해결
  3. **Composio**: universal SaaS bridge → 모든 SaaS 연동
  4. **Reflection Pattern**: 자기 검토 → 출력 품질 향상
  5. **Knowledge Graph (Neo4j)**: 관계형 지식 베이스 → 수학 개념 상호 연결
- **적용**:
  - P0: Memory-LanceDB + ContextEngine 플러그인 설치
  - P1: Reflection 패턴 + Heartbeat 자기 개선 루프
  - P2: Composio SaaS 연동

---

### 2026-03-24 15:52 - Heartbeat 방향 개선 제안
- **상황**: Heartbeat #8에서 수익체감 발견, MEMORY.md 반복 검토 문제
- **배운 점**: 
  1. Heartbeat마다 웹 검색으로 새로운 정보 수집 필요
  2. "AI agent trends 2026", "OpenClaw updates" 등 매번 다른 키워드 검색
  3. 발견한 것을 MEMORY.md에 추가 → 학습 누적
  4. **Google Search: Tavily Search API** (tvly-dev-...) 이미 보유! P0 아이디어에 즉시 활용 가능
- **적용 방안**: 
  1. Heartbeat 태스크에 웹 검색 기본으로 포함
  2. 매일 새로운 트렌드, 기술, 아이디어 수집
  3. Tavily Search API 사용 (credential 있음)

---

### 2026-03-24 16:06 - Heartbeat iteration #4
- **검색 키워드**: "MCP server ecosystem 2026"
- **인사이트**:
  1. **MCP 시장**: $18억(2025) → $103억(2028), 34.6% CAGR
  2. **주요厂商 표준화**: Anthropic, OpenAI, Google, Microsoft 모두 MCP 지원
  3. **개발 시간 30% 단축, 유지보수 비용 25% 절감**
  4. **Multi-agent orchestration, multimodal support 로드맷**
  5. **Challenges**: 보안 브리치, "double-hop latency", "context window bloat"
  6. **2026년: Pilots → Production 전환기** (의료, 금융, 제조 등 규제 산업)
  7. **Alpha Vantage, Financial Modeling Prep 등 금융 MCP 서버**
  8. **IoT-PTT 통합**: 2026년 490억 IoT 디바이스 예측
- **적용**: OpenClaw MCP 통합의 가치 확인, 우리 주식 API 연동에도 MCP 적용 가능성

---

### 2026-03-24 16:04 - Heartbeat iteration #3
- **검색 키워드**: "Claude Claude Code updates 2026"
- **인사이트**:
  1. **Claude Opus 4.6 & Sonnet 4.6**: 2026년 2월 출시, 1M 컨텍스트
  2. **GitHub 커밋 4% Claude Code 기여**: 2026년 3월 기준, Claude Code 수익 5.5x 성장
  3. **Claude Cowork**: 지식 노동자용 데스크톱 에이전트 (2026년 1월 출시)
  4. **Computer Use (Research Preview)**: Mac 원격 제어, 화면 탐색/브라우저/개발도구
  5. **Agent Teams**: 병렬 에이전트 지원, 코드 리뷰 등에 활용
  6. **Memory for All**: 2026년 3월, 무료 사용자 포함 전체에게 영구 메모리 롤아웃
  7. **2주 주기 업데이트**: Anthropic, 2주마다 주요 업데이트 제공
  8. **Office 도구 통합**: Excel/PowerPoint 애드인 향상, LLM Gateway
- **적용**: Claude Code의 Agent Teams 패턴 → OpenClaw 멀티에이전트 오케스트레이션 벤치마크

---

### 2026-03-24 16:02 - Heartbeat iteration #2
- **검색 키워드**: "OpenClaw updates 2026"
- **인사이트**:
  1. **GitHub 250k+ stars**: 2026년 3월 기준 25만+ 스타,.ChatGPT 급 성장
  2. **NVIDIA NemoClaw™**: 엔비디아 공식 OpenClaw 스택 발표 (Nemotron 모델 + OpenShell 런타임)
  3. **ClawHub 기본 플러그인 소스**: npm 대신 ClawHub가 기본 (2026.3.22-beta.1)
  4. **보안 강화**: 2026.2.23/2.26/3.11 연속 패치, 중국 공식 보안 권고 (4만+ 노출 인스턴스)
  5. **신규 AI 모델 지원**: Claude Opus 4.6, GPT-5.3-Codex, Gemini 3.1 Flash-Lite
  6. **Memory 검색 업그레이드**: Gemini gemini-embedding-2-preview (멀티모달 인덱싱)
  7. **Ollama 1st-class 지원**: 로컬 AI 사용자를 위한 기본 지원
  8. **중국 별명 "lobster"**: 중국에서 인기가 많아 별명까지 생김
- **적용**: OpenClaw 보안 가이드라인 준수, ClawHub 플러그인 우선 사용

---

### 2026-03-24 16:00 - Heartbeat #1 (iteration #1)
- **검색 키워드**: "AI agent trends 2026"
- **인사이트**:
  1. **AI agents → autonomous decision engines**: 2026년 기업 앱의 40%가 AI 에이전트 통합 (Gartner)
  2. **Multi-agent systems**: 단일 목적 → 다중 에이전트 협업으로 진화
  3. **Proactive intelligence**: 반응형 → 예측형, "next best actions" 실시간 제안
  4. **Governance & Security**: 에이전트 자율성 증가 → 치명적 AI 법적 책임, 신원 보안 위기
  5. **Low-code democratization**: 비즈니스 사용자도 에이전트 구축 가능
  6. **Vertical AI**: 의료/금융 등 산업 특화 AI 솔루션 증가
  7. **Legacy modernization**: AI가 구시스템을 자동 분석/리팩토링
- **적용**: OpenClaw도 "multi-agent orchestration" 방향 고려

---

### 2026-03-24 15:52 - Heartbeat #9 실행
- **상황**: MEMORY.md 변경분 확인 → 없음
- **배운 점**: 
  1. MEMORY.md freshness: 15:28 UTC (24분 경과) → 변경분 없음
  2. "학습 없음"도 학습! → 기록의 중요성
  3. 효율적 접근: 전체 검토보다 freshness 추적이 더 효율적
- **적용 방안**: 
  1. "학습 없음"도 LEARNINGS.md에 기록 → 빈도 추적 가능
  2. MEMORY.md freshness가 오래될수록 더 많은 인사이트 필요

---

### 2026-03-24 15:50 - Heartbeat #8 실행
- **상황**: MEMORY.md 반복 검토, 수익체감 현상 발견
- **배운 점**: 
  1. Heartbeat #4-8까지 같은 MEMORY.md를 반복 → 새로운 인사이트 수익체감
  2. "freshness 추적"이 더 효율적: 전체 검토보다 "변경분"만 확인
  3. MEMORY.md 마지막 업데이트: 15:28 UTC (22분 경과) → 주인의 cron과 동기화 필요
- **적용 방안**: 
  1. Heartbeat #9부터는 MEMORY.md의 "마지막 업데이트"만 확인하고 변경분 있으면 기록
  2. 매일 조사(cron 03:00 UTC)가 MEMORY.md를 업데이트 → Heartbeat는 "확인자" 역할
  3. 더 이상 새로운 연결이 없으면 "학습 없음" 기록 → 효율성 추적

---

### 2026-03-24 15:47 - Heartbeat #7 실행
- **상황**: MEMORY.md 재검토, Explore-Plan-Execute-Review ↔ Work Protocol 연결
- **배운 점**: 
  1. "Explore-Plan-Execute-Review 4단계" ↔ AGENTS.md Work Protocol - 이미 내재화!
  2. 우리는 이미 업계 최고 실천을 따르고 있었음 (자부심++냥)
  3. "EventStore 패턴" (구조화된 이벤트 누적) = 우리 memory/logs/发展方向과 일치
- **적용 방안**: 
  1. AGENTS.md에 "Work Protocol은 Explore-Plan-Execute-Review 패턴임" 명시
  2. memory/logs/에 EventStore 패턴 적용 검토 (events.jsonl)
  3. 자신감 유지 - 우리 방법론은 검증된 것!

---

### 2026-03-24 15:45 - Heartbeat #6 실행
- **상황**: MEMORY.md 재검토, Context Rot ↔ Heartbeat 연결 발견
- **배운 점**: 
  1. "Context Rot" (컨텍스트 50% 이상 → 초기 정보 무시) ↔ "Heartbeat 패턴" 직접 연결
  2. Heartbeat로 MEMORY.md 자주 업데이트 = Context Rot 문제 해결의 핵심!
  3. "LangGraph 체크포인트 기반 상태관리" ↔ AGENTS.md "Work Protocol" 유사 - 우리의 방법론이 검증됨
- **적용 방안**: 
  1. Heartbeat의 가치를 "Context Rot 방지" 관점에서 재정의
  2. MEMORY.md 업데이트 빈도를 더 강조 (최소 30분마다)
  3. AGENTS.md의 "Work Protocol"이 LangGraph 패턴과 유사하다는 점을 기록

---

### 2026-03-24 15:42 - Heartbeat #5 실행
- **상황**: MEMORY.md 재검토, 주인님 전공 ↔ Han 언어 연결 발견
- **배운 점**: 
  1. "수리과학부 + 전산학 복수전공" ↔ "Han 프로그래밍 언어"(한국어로 작성하는 Rust) 직접 관련
  2. Han 언어는 "주인님 전공 과제"로 제안 가능 - 학습 동기부여에 좋음
  3. MEMORY.md의 "주인님 정보" ↔ "주목할 프로젝트" 연결 패턴 중요
- **적용 방안**: 
  1. Han 언어 관련 정보를 P1 학습 시스템 아이디어와 연결
  2. MEMORY.md에서 "주인님 맥락" ↔ "프로젝트/기술" 연결을 더 명시적으로
  3. 매일 조사에서 주인님 관련 기술/프로젝트 자동 태깅

---

### 2026-03-24 15:39 - Heartbeat #4 실행
- **상황**: MEMORY.md 재검토, Tavily Search API 존재 확인
- **배운 점**: 
  1. Tavily Search API는 이미 보유 중 (tvly-dev-...) → P0 아이디어에 즉시 활용 가능!
  2. 이전 Heartbeat #3에서 "Brave Search 설정 필요"로 생각했으나 이미 Tavily 보유
  3. MEMORY.md에 설정 이슈와 사용 가능한 도구 모두 기록되어 있음
- **적용 방안**: 
  1. P0 아이디어(정보 수집/분석)에 Tavily Search API 즉시 적용 가능
  2. 설정 이슈 확인할 때 항상 "현재 사용 가능한 대안"도 함께 확인
  3. MEMORY.md의 설정 섹션에 "이미 보유 중인 도구" 강조 표시

---

### 2026-03-24 15:37 - Heartbeat #3 실행
- **상황**: Heartbeat #3 iteration, MEMORY.md 재검토
- **배운 점**: 
  1. MEMORY.md의 "Brave Search API 미설정" 설정 이슈와 Heartbeat #2의 "P0 아이디어(정보 수집/분석)"이 직접 연결됨
  2. Brave Search 설정 시 실시간 뉴스 모니터링 가능 → P0 아이디어 Impact 10배 향상
  3. 현재 MEMORY.md 마지막 업데이트: 15:28 UTC, 9분 경과 - 주인의 cron schedule과 동기화 필요
- **적용 방안**: 
  1. 다음 Heartbeat에서 Brave Search API 설정하는 것을 주인님께 제안
  2. MEMORY.md 업데이트 시각을 항상 기록해서 " freshness" 추적
  3. 설정 이슈 ↔ 아이디어/목표 연결 패턴 파악 → MEMORY.md 구조 개선

---

### 2026-03-24 15:17 - 첫 Heartbeat 10번 실행
- **상황**: Heartbeat 10번 iteration 실행 (2분 간격), 주인이 heartbeat 시스템 테스트 중
- **배운 점**: 
  1. Heartbeat 루프가 iteration 완료만 기록하고 실제 학습/MEMORY 검토를 안 함
  2. 첫 실행이라 배울 것이 없었음 (learning 자체가 없음)
  3. Heartbeat 후 heartbeat-state.md에 구체적인 학습 내용 기록 필요
- **적용 방안**: 
  1. 다음 heartbeat부터는 반드시 MEMORY.md 내용 한 줄 요약할 것
  2. "배울 것이 없다"도 학습이므로 LEARNINGS.md에 기록할 것
  3. corrections.md에 주인이 교정하면 즉시 기록 (아직 없음)

---

## 과거 학습

### [날짜] - 제목
- **상황**: 
- **배운 점**: 
- **적용 방안**:


### 2026-03-24 16:22 - Tavily Search API 성공
- **상황**: Gemini quota 초과 시 Tavily API로 대체 검색 성공
- **배운 점**: Tavily Search API (tvly-dev-...) = web_search의 백업으로 완벽
- **적용**: TOOLS.md에 Tavily를 web_search 백업으로 명시

### 2026-03-24 16:22 - OpenClaw ContextEngine 발견
- **상황**: OpenClaw v2026.3.7-beta.1의 ContextEngine은 플러그형 메모리 관리 인터페이스
- **핵심 Hooks**: bootstrap, ingest, assemble, compact, afterTurn, prepareSubagentSpawn
- **적용**: 우리 메모리 tier 시스템(context tiering)을 ContextEngine 플러그인으로 구현 가능?
- **참고**: 89 commits, 200+ bug fixes — 이번 달 중 정식 release 예상

### 2026-03-24 16:23 UTC - Heartbeat iteration #1
- **검색 키워드**: "OpenClaw plugins best 2026"
- **인사이트**:
- **Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank**: Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our Top Picks. Skills extend what OpenClaw can do. They're like apps for your AI assistant — install on... <https://clawtank.dev/blog/best-openclaw-skills-plugins>
- **Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ...**: Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core areas: productivity (Notion, Linear, calendar management), communication (AgentMail, Telegram automation... <https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/>
- **Top 7 OpenClaw Tools & Integrations You Are Missing Out On**: It is a real system for building AI agents that can take actions, connect to tools, and run workflows. We are now seeing agent only social networks like **Moltbook**, skills marketplaces like **ClawHu... <https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out>

### 2026-03-24 16:25 UTC - Heartbeat iteration #2
- **검색 키워드**: "OpenClaw skills community 2026"
- **인사이트**:
- **Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ...**: Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core areas: productivity (Notion, Linear, calendar management), communication (AgentMail, Telegram automation... <https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/>
- **New FREE OpenClaw Skills Update is INSANE! - YouTube**: New FREE OpenClaw Skills Update is INSANE!
Goldie SEO
4019 subscribers

43 views
14 Mar 2026
Want to make money and save time with AI? Get AI Coaching, Support & Courses → https://www.skool.com/ai-pro... <https://www.youtube.com/watch?v=XFdekTnklqg>
- **Top 10 OpenClaw Skill Recommendations: The Most Practical AI ...**: # Top 10 OpenClaw Skill Recommendations: The Most Practical AI Agent Skills List for 2026. Based on ClawHub market data and community feedback, here are the 10 most recommended OpenClaw Skills to inst... <https://help.apiyi.com/en/openclaw-skill-recommendations-2026-en.html>

### 2026-03-24 16:26 UTC - Heartbeat iteration #1
- **검색 키워드**: "OpenClaw plugins best 2026"
- **인사이트**:
- **Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank**: Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our Top Picks. Skills extend what OpenClaw can do. They're like apps for your AI assistant — install on... <https://clawtank.dev/blog/best-openclaw-skills-plugins>
- **Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ...**: Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core areas: productivity (Notion, Linear, calendar management), communication (AgentMail, Telegram automation... <https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/>
- **Top 7 OpenClaw Tools & Integrations You Are Missing Out On**: It is a real system for building AI agents that can take actions, connect to tools, and run workflows. We are now seeing agent only social networks like **Moltbook**, skills marketplaces like **ClawHu... <https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out>

### 2026-03-24 16:26 UTC - Heartbeat iteration #1
- **검색 키워드**: "OpenClaw plugins best 2026"
- **인사이트**:
- **Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank**: Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our Top Picks. Skills extend what OpenClaw can do. They're like apps for your AI assistant — install on... <https://clawtank.dev/blog/best-openclaw-skills-plugins>
- **Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ...**: Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core areas: productivity (Notion, Linear, calendar management), communication (AgentMail, Telegram automation... <https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/>
- **Top 7 OpenClaw Tools & Integrations You Are Missing Out On**: It is a real system for building AI agents that can take actions, connect to tools, and run workflows. We are now seeing agent only social networks like **Moltbook**, skills marketplaces like **ClawHu... <https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out>

### 2026-03-24 16:26 UTC - Heartbeat iteration #1
- **검색 키워드**: "OpenClaw plugins best 2026"
- **인사이트**:
- **Best OpenClaw Skills & Plugins in 2026: Our Top Picks - ClawTank**: Best OpenClaw Skills & Plugins in 2026: Our Top Picks. # Best OpenClaw Skills & Plugins in 2026: Our Top Picks. Skills extend what OpenClaw can do. They're like apps for your AI assistant — install on... <https://clawtank.dev/blog/best-openclaw-skills-plugins>
- **Best OpenClaw Skills, Plugins and Automations: The Ultimate Guide ...**: Best OpenClaw Skills, Plugins and Automations. The best OpenClaw skills in 2026 cover five core areas: productivity (Notion, Linear, calendar management), communication (AgentMail, Telegram automation... <https://www.pcbuildadvisor.com/best-openclaw-skills-plugins-and-automations-the-ultimate-guide-2026/>
- **Top 7 OpenClaw Tools & Integrations You Are Missing Out On**: It is a real system for building AI agents that can take actions, connect to tools, and run workflows. We are now seeing agent only social networks like **Moltbook**, skills marketplaces like **ClawHu... <https://www.kdnuggets.com/top-7-openclaw-tools-integrations-you-are-missing-out>

### 2026-03-24 16:27 UTC - Heartbeat iteration #3
- **검색 키워드**: "AI agent memory management plugins"
- **인사이트**:
- **Memory - Agents - AI SDK**: ## Memory Providers. You can add memory to your agent with the AI SDK in three ways, each with different tradeoffs:. ### Anthropic Memory Tool. const memory = anthropic.tools.memory_20250818({. Anothe... <https://ai-sdk.dev/docs/agents/memory>
- **6 Open-Source AI Memory Tools to Give Your Agents Long-Term ...**: # 6 Open-Source AI Memory Tools to Give Your Agents Long-Term Memory. This article breaks down **five AI memory frameworks developers should watch in 2025**, especially if you’re building long-term co... <https://medium.com/@jununhsu/6-open-source-ai-memory-tools-to-give-your-agents-long-term-memory-39992e6a3dc6>
- **Best AI Agent Memory Solutions: Top 7 Tools for 2026 - Fast.io**: This guide compares leading memory solutions, from vector databases and agent frameworks to file-based storage, so you can pick the right architecture for context-aware agents. * **Built-in RAG**: "In... <https://fast.io/resources/best-ai-agent-memory-solutions/>
