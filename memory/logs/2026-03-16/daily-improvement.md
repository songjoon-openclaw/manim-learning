# Daily Self-Improvement Report — 2026-03-16 03:00 UTC

## 조사 출처
- Hacker News 최신 트렌드 (2026-03-16 03:00 UTC 기준)
- GitHub Trending (오늘 최다 스타 프로젝트)
- Simon Willison의 Agentic Engineering Patterns 가이드
- 각 GitHub 프로젝트 README 직접 분석

---

## 1. 오늘의 주요 기사 & 기술 트렌드 (10개+)

### 기사 1: "What Is Agentic Engineering?" — Simon Willison
- **URL:** simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/
- **핵심:** "에이전틱 엔지니어링"이라는 용어 정착 중. 코딩 에이전트(Claude Code, Codex, Gemini CLI)를 활용한 소프트웨어 개발 방법론. "Agents run tools in a loop to achieve a goal" — 에이전트의 본질적 정의. 코드 실행 능력이 핵심 차별점. 인간의 역할은 "무엇을 만들지 결정"으로 이동.

### 기사 2: "Chrome DevTools MCP" — Chrome for Developers
- **URL:** developer.chrome.com/blog/chrome-devtools-mcp-debug-your-browser-session
- **핵심:** Chrome M144(Beta)에서 코딩 에이전트가 실행 중인 브라우저 세션에 직접 연결 가능. `--autoConnect` 옵션으로 활성 세션 재사용. 로그인 상태 유지 채로 AI가 디버깅 가능. MCP 프로토콜 기반. 사용자 권한 확인 다이얼로그 포함.

### 기사 3: Red/Green TDD — Simon Willison Agentic Patterns
- **핵심:** 코딩 에이전트에 TDD가 특히 잘 맞는 이유: (1) 에이전트가 동작 안 하는 코드 쓰는 위험 방지, (2) 필요 없는 코드 만드는 위험 방지. "red/green TDD"라는 짧은 프롬프트만으로 전체 TDD 워크플로우 실행 가능. 모든 좋은 모델이 이 약어를 이해함.

### 기사 4: Anti-patterns in Agentic Engineering
- **핵심:** 가장 흔하고 짜증나는 안티패턴 — 리뷰 안 한 PR 올리기. 에이전트가 만든 코드도 반드시 직접 검토 후 PR. 좋은 에이전틱 PR 특징: (1) 코드가 실제 동작함을 확인, (2) 리뷰 부담 줄이는 작은 단위, (3) 상위 목표 설명 컨텍스트 포함, (4) 에이전트가 쓴 PR 설명도 검토 필수.

### 기사 5: OpenViking — volcengine (ByteDance계열)
- **GitHub:** volcengine/OpenViking (⭐12,622 | 오늘 +1,870)
- **핵심:** AI 에이전트 전용 "컨텍스트 데이터베이스". 기존 RAG의 한계(파편화, 정보손실, 불투명성) 극복. **파일시스템 패러다임**으로 메모리/리소스/스킬을 통합 관리. L0/L1/L2 3계층 구조로 필요할 때만 로드 → 토큰 절약. 디렉토리 기반 재귀 검색으로 정밀도 향상. 세션 자동 압축 + 장기 메모리 추출. Python + Go + C++ 구성. `pip install openviking`

### 기사 6: superpowers — obra (⭐86,248 | 오늘 +1,867)
- **GitHub:** obra/superpowers
- **핵심:** 에이전트를 위한 완전한 소프트웨어 개발 워크플로우. 코딩 에이전트가 자동으로 아래 스킬들을 적용:
  - `brainstorming` — 코드 작성 전 스펙 정제
  - `writing-plans` — 2-5분 단위 태스크로 분해
  - `subagent-driven-development` — 서브에이전트 병렬 실행
  - `test-driven-development` — RED-GREEN-REFACTOR 강제
  - `requesting-code-review` — 심각도별 이슈 보고
  - `using-git-worktrees` — 격리된 작업 공간
  Claude Code 공식 플러그인 마켓플레이스에서 설치 가능: `/plugin install superpowers@claude-plugins-official`

### 기사 7: learn-claude-code — shareAI-lab (⭐28,142 | 오늘 +872)
- **GitHub:** shareAI-lab/learn-claude-code
- **핵심:** "Bash is all you need" — Claude Code 같은 에이전트를 0→1로 만드는 12단계 학습 프로젝트. 핵심 에이전트 루프: `messages[] → LLM → response → tool_use? → execute → append → loop`. 12개 세션이 각각 하나의 메커니즘 추가. s12에서 완전한 subagent + worktree 격리 달성.

### 기사 8: MiroFish — 盛大그룹 지원 (⭐27,547 | 오늘 +2,782)
- **GitHub:** 666ghj/MiroFish
- **핵심:** 다중 에이전트 기반 **예측 엔진**. "씨앗 정보(뉴스, 정책, 금융 신호)" 업로드 → 고충실도 디지털 세계 자동 구축 → 수천 개의 독립 인격 에이전트가 자유 상호작용 → 예측 리포트 생성. GraphRAG + Zep 장기 메모리 활용. OASIS(CAMEL-AI) 시뮬레이션 엔진 기반.

### 기사 9: cognee — topoteretes
- **GitHub:** topoteretes/cognee
- **핵심:** AI 에이전트 메모리를 위한 "지식 엔진". 벡터 검색 + 그래프 데이터베이스 결합. 온톨로지 기반 그라운딩 + 멀티모달 지원. 6줄 코드로 AI 메모리 구축: `add → cognify → search`. 에이전트 간 지식 공유, 피드백 학습, OTEL 감사 추적 지원. arXiv 논문 발표됨 (2505.24478).

### 기사 10: Lightpanda Browser (⭐18,839 | 오늘 +1,335)
- **GitHub:** lightpanda-io/browser
- **핵심:** AI 자동화를 위해 특별 설계된 헤드리스 브라우저. Chromium/WebKit 포크가 아닌 **Zig로 새로 작성**. Chrome 대비 메모리 9배 절약, 속도 11배 향상. Playwright/Puppeteer/chromedp와 CDP 호환. Docker 지원. AI 에이전트의 웹 스크래핑/테스팅에 최적화.

### 기사 11: anthropics/claude-plugins-official
- **핵심:** Anthropic이 관리하는 공식 Claude Code 플러그인 마켓플레이스. 내부 플러그인(`/plugins/`) + 외부 파트너/커뮤니티 플러그인(`/external_plugins/`). 표준 구조: `plugin.json` + `.mcp.json` + commands/agents/skills. `/plugin install {name}@claude-plugin-directory`로 설치.

### 기사 12: GitNexus (⭐14,467 | 오늘 +451)
- **GitHub:** abhigyanpatwari/GitNexus
- **핵심:** 서버 없는 코드 인텔리전스 엔진. 브라우저에서 완전 실행. GitHub 레포 또는 ZIP 드롭 → 인터랙티브 지식 그래프 생성 + 내장 Graph RAG 에이전트. 코드 탐색/이해에 특화.

---

## 2. 놓친 기술/활용 사례 5개+

### 놓친 것 1: MCP (Model Context Protocol) 기반 도구 생태계 급성장
- Chrome DevTools MCP, 각종 서드파티 MCP 서버들이 폭발적으로 증가
- **우리 적용 가능성:** OpenClaw가 MCP 서버로서 다른 도구들과 연동 가능한지 검토 필요
- Gemini CLI도 MCP 설정 지원 (chrome-devtools-mcp 예시에서 확인)

### 놓친 것 2: 파일시스템 패러다임 컨텍스트 관리 (OpenViking 방식)
- L0/L1/L2 계층적 로딩 → **우리 AGENTS.md 구조와 유사하지만 더 정교함**
- 우리는 모든 컨텍스트를 세션 시작 시 일괄 로드 → OpenViking 방식은 필요할 때 로드
- **적용 제안:** MEMORY.md/SOUL.md/USER.md를 중요도에 따라 L0/L1/L2로 분류

### 놓친 것 3: Git Worktree 기반 병렬 에이전트 개발
- superpowers의 `using-git-worktrees` 스킬 — 각 서브에이전트가 독립 브랜치+디렉토리에서 작업
- **우리 현황:** sessions_spawn으로 서브에이전트 실행하지만 워크트리 격리 없음
- **적용 제안:** 큰 작업 시 `git worktree add -b feature-xxx /tmp/worktree-xxx` 활용

### 놓친 것 4: 다중 에이전트 시뮬레이션/예측 (MiroFish 방식)
- 수천 개 에이전트로 현실 시뮬레이션 → 의사결정 지원
- GraphRAG + Zep 장기 메모리 조합
- **현재 우리:** 단일 에이전트 + 파일 기반 메모리 → 다중 에이전트 협업으로 발전 가능

### 놓친 것 5: 서브에이전트 주도 개발(Subagent-Driven Development)
- superpowers의 SDD: 태스크당 새 서브에이전트 → 2단계 리뷰(스펙 준수 + 코드 품질)
- **우리 현황:** 서브에이전트 사용하지만 체계적 리뷰 루프 없음
- **적용 제안:** 모든 서브에이전트 작업에 명시적 검증 체크리스트 추가

### 놓친 것 6: 경량 헤드리스 브라우저 (AI 자동화 특화)
- Lightpanda: 9x 메모리 절약, 11x 속도 향상
- **현재 우리:** browser 도구로 Chromium 사용 → 무거움
- **적용 가능성:** 스크래핑/테스팅 작업에 Lightpanda 고려 가능

### 놓친 것 7: 지식 그래프 + 에이전트 메모리 (cognee/GitNexus)
- 우리 MEMORY.md는 선형 텍스트 → 그래프 구조 메모리가 더 효율적
- 관계 기반 검색 가능 → 더 정확한 컨텍스트 리콜

---

## 3. 개선 제안

### 제안 A: 스킬 시스템에 TDD 스킬 추가 ⭐ 우선순위 높음
- superpowers의 `test-driven-development` 스킬처럼, 코드 작업 시 RED-GREEN-REFACTOR 강제
- AGENTS.md에 "코드 작업 = 항상 TDD" 규칙 추가
- 프롬프트: "Use red/green TDD for all code changes"

### 제안 B: 계층적 컨텍스트 로딩 도입
- 현재: 세션 시작 시 모든 파일 로드 (SOUL.md + AGENTS.md + USER.md + MEMORY.md)
- 개선: 
  - L0 (항상): SOUL.md (인격), IDENTITY.md (정체성)
  - L1 (메인 세션): USER.md, MEMORY.md
  - L2 (필요시): memory/YYYY-MM-DD.md, 특정 스킬
- 토큰 절약 + 더 빠른 응답

### 제안 C: 서브에이전트 작업에 2단계 리뷰 루프 추가
- 서브에이전트 완료 후: (1) 스펙 준수 확인 → (2) 코드 품질 확인
- AGENTS.md "Work Reporting Protocol"에 검증 단계 명시

### 제안 D: Git Worktree 활용 규칙
- 큰 기능 작업 시 worktree 사용 표준화
- AGENTS.md "Git Auto-Sync Rules"에 worktree 규칙 추가
- 격리된 실험 가능 → 메인 브랜치 안전

### 제안 E: Brave Search API 설정 (또는 대안)
- web_search 도구가 현재 Brave API 키 없어서 작동 안 함
- 주인님께: `openclaw configure --section web`으로 Brave API 키 설정 요청
- 대안: Tavily API (TOOLS.md에 이미 키 있음) 활용 극대화

### 제안 F: MCP 서버 연동 탐색
- Chrome DevTools MCP, GitHub MCP 등 활용 가능성
- OpenClaw의 browser 도구 대신 Chrome DevTools MCP로 더 정밀한 브라우저 제어 가능

---

## 4. 오늘 조사한 GitHub 프로젝트 요약 (5개+)

| 프로젝트 | 스타 | 오늘 | 언어 | 핵심 |
|---------|------|------|------|------|
| volcengine/OpenViking | 12,622 | +1,870 | Python | AI 에이전트 컨텍스트 DB |
| obra/superpowers | 86,248 | +1,867 | Shell | 에이전트 개발 워크플로우 |
| 666ghj/MiroFish | 27,547 | +2,782 | Python | 다중 에이전트 예측 엔진 |
| shareAI-lab/learn-claude-code | 28,142 | +872 | TypeScript | Claude Code 학습 프로젝트 |
| lightpanda-io/browser | 18,839 | +1,335 | Zig | AI용 경량 헤드리스 브라우저 |
| topoteretes/cognee | (trending) | - | Python | 6줄 AI 메모리 엔진 |
| anthropics/claude-plugins-official | (trending) | - | - | 공식 Claude 플러그인 마켓 |
| abhigyanpatwari/GitNexus | 14,467 | +451 | TypeScript | 브라우저 내 코드 지식 그래프 |

---

## 5. 각 프로젝트 최신 feature/패턴 정리

### OpenViking — 최신 기능
- L0/L1/L2 계층 구조 컨텍스트 로딩
- 시각화된 검색 궤적 (디버깅 지원)
- 자동 세션 압축 + 장기 메모리 추출
- litellm 통합 (Claude, Gemini, DeepSeek 등 통합 접근)
- Python + Rust CLI (`ov_cli`) 이중 인터페이스

### superpowers — 최신 스킬 목록
- `brainstorming` — Socratic 설계 정제
- `writing-plans` — 2-5분 단위 태스크 분해
- `subagent-driven-development` — 2단계 리뷰 (스펙 + 품질)
- `test-driven-development` — RED-GREEN-REFACTOR 강제
- `systematic-debugging` — 4단계 근본 원인 분석
- `dispatching-parallel-agents` — 동시 서브에이전트
- Claude Code 공식 마켓플레이스 플러그인으로 배포

### learn-claude-code — 학습 아키텍처
- s01: 기본 루프 (1 tool + 1 loop = agent)
- s04: 서브에이전트 (독립 messages[] 컨텍스트)
- s05: 필요 시 지식 로드 (system prompt 아닌 tool_result로 주입)
- s06: 3계층 컨텍스트 압축 전략
- s07: 파일 기반 태스크 그래프 (의존성 포함)
- s09: 영구 팀메이트 + 비동기 mailbox
- s12: worktree 격리 (태스크 ID = worktree ID)

### MiroFish — 기술 스택
- GraphRAG 기반 지식 그래프 구축
- Zep Cloud 장기 메모리
- OASIS(CAMEL-AI) 시뮬레이션 엔진
- 이중 플랫폼 병렬 시뮬레이션
- ReportAgent + 도구셋으로 심층 분석

### Lightpanda — 기술 특징
- Zig 언어로 처음부터 재작성
- CDP(Chrome DevTools Protocol) 완전 호환
- Playwright/Puppeteer API 그대로 사용 가능
- Docker 공식 이미지 (amd64/arm64)
- 메모리: Chrome의 1/9, 속도: Chrome의 11배

---

## 6. 우리 Workspace에 적용 가능한 패턴 3개+

### 패턴 1: "Load on Demand" 컨텍스트 관리 ⭐⭐⭐
**출처:** learn-claude-code s05 + OpenViking L0/L1/L2
**현황:** 세션 시작 시 모든 파일 일괄 로드 → 토큰 낭비
**적용 방법:**
```
L0 (항상 로드): SOUL.md, IDENTITY.md → 핵심 인격
L1 (메인 세션만): USER.md, MEMORY.md → 개인 컨텍스트
L2 (요청 시): memory/YYYY-MM-DD.md, 특정 스킬 SKILL.md
```
**기대 효과:** 세션당 토큰 20-30% 절약, 더 빠른 응답

### 패턴 2: 태스크별 서브에이전트 격리 + 2단계 검증 ⭐⭐⭐
**출처:** superpowers subagent-driven-development + learn-claude-code s12
**현황:** 서브에이전트 실행 후 결과 직접 반영 → 검증 미흡
**적용 방법:**
1. 큰 태스크 → `git worktree add -b task-xxx /tmp/ws-xxx` 격리 실행
2. 완료 후 (1) 스펙 준수 확인 → (2) 코드 품질 확인
3. 두 검증 통과 시에만 main 브랜치 merge
**AGENTS.md 추가 내용:**
```
## 서브에이전트 검증 프로토콜
1. 서브에이전트 완료 → 스펙 준수 확인
2. 스펙 통과 → 코드 품질 확인 (Gemini 2차 검증)
3. 두 검증 통과 → 주인님 보고 후 merge
```

### 패턴 3: Red/Green TDD 강제화 ⭐⭐
**출처:** superpowers test-driven-development + Simon Willison 가이드
**현황:** 코드 작성 시 테스트 없이 구현 → 회귀 버그 위험
**적용 방법:**
1. 코드 작업 요청 → 먼저 실패하는 테스트 작성
2. 테스트 실패 확인 (RED)
3. 최소한의 코드로 테스트 통과 (GREEN)
4. 리팩토링 (REFACTOR)
5. 각 단계 커밋
**AGENTS.md 추가:**
```
## 코드 작업 = 항상 TDD
모든 코드 변경: 테스트 먼저 → 실패 확인 → 구현 → 통과 확인 → 커밋
```

### 패턴 4: 파일 기반 태스크 그래프 (의존성 관리) ⭐⭐
**출처:** learn-claude-code s07
**현황:** 큰 작업 시 태스크 순서/의존성 관리 비체계적
**적용 방법:**
```json
// memory/logs/YYYY-MM-DD/tasks.json
{
  "tasks": [
    {"id": "t1", "name": "...", "deps": [], "status": "done"},
    {"id": "t2", "name": "...", "deps": ["t1"], "status": "pending"}
  ]
}
```
이 파일 기반으로 서브에이전트 실행 순서 자동 조정

---

## 7. 오늘의 인사이트 요약

1. **에이전틱 엔지니어링이 표준화되고 있다** — superpowers 86K 스타, 플러그인 마켓 등장
2. **컨텍스트 관리가 핵심 과제** — OpenViking, cognee, learn-claude-code 모두 같은 문제 해결
3. **TDD는 에이전트 시대에 더 중요해졌다** — 자동 코드 생성의 신뢰성 보장 수단
4. **MCP 생태계 폭발적 성장** — Chrome DevTools MCP, 각종 도구 연동
5. **다중 에이전트 협업이 다음 단계** — MiroFish, superpowers SDD 모두 이 방향
6. **경량화 트렌드** — Lightpanda(Zig), Flash 모델들 — 속도/비용 최적화
7. **서브에이전트 격리는 필수** — worktree, 독립 컨텍스트, 별도 mailbox

---

## 8. 내일 해볼 것

- [ ] Brave Search API 키 설정 (주인님께 요청)
- [ ] AGENTS.md에 TDD 코드 작업 규칙 추가
- [ ] AGENTS.md에 서브에이전트 2단계 검증 프로토콜 추가
- [ ] superpowers 플러그인 설치 가능한지 확인
- [ ] 계층적 컨텍스트 로딩 방식 실험 (L0/L1/L2)
- [ ] Git worktree 활용 표준 절차 문서화

---

*조사 시각: 2026-03-16 03:00 UTC*
*다음 조사: 2026-03-17 03:00 UTC (daily-self-improvement-3am cron)*
