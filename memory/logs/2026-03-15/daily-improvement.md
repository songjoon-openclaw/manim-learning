# 🐱 Daily Self-Improvement Report — 2026-03-15 (03:00 UTC)

**세션 목적:** 44k 토큰 전부 활용한 AI 에이전트/OpenClaw 생태계 심층 조사

---

## 📡 섹션 1: GitHub 트렌딩 — 이번 주 핵심 프로젝트 (Python, 주간 기준)

### 1. volcengine/OpenViking ⭐ 10.7k (+4,652/wk)
- **핵심:** AI 에이전트를 위한 오픈소스 Context Database
- **철학:** 파일시스템 패러다임으로 메모리/리소스/스킬을 통합 관리
- **기술 포인트:**
  - L0/L1/L2 3-tier 컨텍스트 로딩 (토큰 절약)
  - Directory Recursive Retrieval — 디렉토리 포지셔닝 + 시멘틱 검색 조합
  - 시각화된 검색 궤적 (RAG 블랙박스 문제 해결)
  - 자동 세션 요약 → 장기 메모리 추출
  - LiteLLM 통해 Anthropic/Gemini/DeepSeek 모두 지원
- **우리와의 관련성:** 현재 MEMORY.md + memory/*.md 패턴과 유사하나, OpenViking은 L0/L1/L2 계층 구조로 토큰 소비를 훨씬 정교하게 제어함. **계층적 메모리 로딩 패턴 도입 고려.**

### 2. NousResearch/hermes-agent ⭐ 7.2k (+5,004/wk)
- **핵심:** "The agent that grows with you" — 자기 개선 루프 내장 에이전트
- **주요 기능:**
  - FTS5 세션 검색 + LLM 요약으로 크로스세션 회상
  - Honcho 기반 사용자 모델링 (대화로 사용자 프로필 자동 구축)
  - 자율 스킬 생성 (복잡한 작업 후 자동으로 스킬 추출)
  - Telegram/Discord/Slack/WhatsApp/Signal 모두 지원
  - Atropos RL 환경 (자기 RL 훈련 데이터 생성 가능!)
  - **`hermes claw migrate`** 명령으로 OpenClaw 마이그레이션 지원
- **우리와의 관련성:** OpenClaw와 직접 경쟁. 우리 SOUL.md/MEMORY.md 구조가 Hermes로 마이그레이션 가능하다는 점은 위협이자 벤치마크. **스킬 자동 생성 패턴 참고 가치 높음.**

### 3. bytedance/deer-flow ⭐ 30.6k (+5,106/wk) — GitHub #1 (2026-02-28)
- **핵심:** 오픈소스 SuperAgent Harness (v2.0 완전 재작성)
- **주요 기능:**
  - LangGraph 기반 멀티에이전트 오케스트레이션
  - Claude Code 통합 (공식 언급!)
  - Kubernetes 기반 샌드박스 실행 (격리된 코드 실행)
  - IM 채널: Telegram/Slack/Feishu 자동 연결
  - MCP 서버 + OAuth 토큰 플로우 지원
  - InfoQuest (BytePlus 인텔리전트 검색) 통합
- **우리와의 관련성:** DeerFlow 2.0이 OpenClaw와 유사한 방향. Claude Code 통합 패턴, MCP 서버 OAuth 플로우는 우리 스킬 개발에 참고 가능.

### 4. vectorize-io/hindsight ⭐ 3.9k (+1,477/wk)
- **핵심:** "Agent Memory That Learns" — 단순 기억이 아니라 학습하는 메모리
- **주요 기능:**
  - LongMemEval 벤치마크 SOTA (Jan 2026)
  - 2줄 코드로 기존 에이전트에 메모리 주입 (LLM Wrapper 패턴)
  - retain/recall/reflect 3-단계 API
  - Fortune 500 기업 프로덕션 사용 중
  - Virginia Tech + The Washington Post에서 독립 재현 확인
  - `npx skills add` 로 Claude Code 스킬로 설치 가능
- **우리와의 관련성:** 현재 MEMORY.md 방식보다 훨씬 정교한 메모리 시스템. **retain/recall/reflect 패턴은 우리 메모리 설계에 바로 적용 가능한 개념.**

### 5. Q00/ouroboros ⭐ 1.3k (+401/wk)
- **핵심:** "Stop prompting. Start specifying." — TDD보다 먼저 사양(spec)을 검증하는 시스템
- **주요 기능:**
  - Claude Code 플러그인으로 설치
  - Interview → Seed → Execute → Evaluate → Evolve 루프
  - Socratic 질문으로 숨겨진 가정 노출
  - Double Diamond 방법론 (Wonder→Ontology→Design→Evaluation)
  - Ontology similarity ≥ 0.95 달성 시 수렴
  - EventStore 기반 상태 지속성 (세션 재시작 후에도 계속)
- **우리와의 관련성:** 코딩 작업 전 사양 명확화. AGENTS.md의 "계획 먼저 제출" 원칙과 철학 일치. **복잡한 개발 작업에서 ooo interview 패턴 도입 가치 있음.**

### 6. teng-lin/notebooklm-py ⭐ 5.7k (+2,293/wk)
- **핵심:** Google NotebookLM 비공식 Python API + OpenClaw/Claude Code 스킬
- **주요 기능:**
  - 웹 UI에서 제공하지 않는 기능 노출 (배치 다운로드, PPTX 내보내기 등)
  - Audio Overview (팟캐스트), 비디오, 슬라이드, 퀴즈 생성
  - `npx skills add` 호환 스킬 포함 (OpenClaw 직접 지원!)
- **우리와의 관련성:** OpenClaw 스킬로 NotebookLM 연동 가능. **연구/학습 자동화 파이프라인 구축에 활용 가능.**

### 7. AstrBotDevs/AstrBot ⭐ 24.5k (+4,925/wk)
- **핵심:** OpenClaw 대안으로 명시된 오픈소스 에이전트 IM 플랫폼
- **주요 기능:**
  - 1000+ 커뮤니티 플러그인
  - QQ/WeChat/WeChat Work/Feishu/DingTalk/Telegram/Slack
  - Agent Sandbox (격리 실행)
  - WebUI + Web ChatUI
  - 역할극 & 감정적 동반자 기능 (우리 고양이 AI와 유사한 방향!)
  - Dify/Coze/Alibaba Cloud Bailian 통합
- **우리와의 관련성:** 가장 직접적인 OpenClaw 경쟁자. 1000+ 플러그인 생태계가 우리보다 훨씬 큼. **플러그인 생태계 구축 방향 참고.**

### 8. 666ghj/MiroFish ⭐ 24.4k (+17,623/wk) ← 이번 주 최대 상승
- **핵심:** 다중 에이전트 기반 예측 엔진 (군집 지능)
- **주요 기능:**
  - 현실 시드(뉴스/정책/금융 신호)로 평행 디지털 세계 구축
  - 수천 개 에이전트가 독립 인격+장기 기억으로 사회 진화 시뮬레이션
  - GraphRAG 기반 그래프 구축
  - Zep Cloud + GraphRAG 조합
  - 홍루몽 잃어버린 결말 예측 데모 (창의적 활용!)
- **우리와의 관련성:** 다중 에이전트 시뮬레이션 패턴. 스토리텔링/창의적 세계 구축에 활용 가능.

---

## 📰 섹션 2: 최신 뉴스 & 기사 요약

### 1. Anthropic — Claude Partner Network 출범 (2026-03-14)
- $1억 달러 투자 약정
- Claude Certified Architect (Foundations) 기술 인증 도입
- Code Modernization 스타터 킷 (레거시 코드 마이그레이션 지원)
- 파트너 팀 5배 확대, 전담 Applied AI 엔지니어 배치
- Accenture: 30,000명 Claude 전문가 훈련 중
- 에이전트 코딩이 엔터프라이즈의 최우선 수요임을 공식 확인

### 2. Hacker News 트렌딩 (2026-03-15 기준)
- **Han 프로그래밍 언어** (한국어로 작성하는 Rust 기반 언어) — 쇼HN 111pts
  - xodn348 개발, Rust 기반, 한국어 키워드
  - 우리 주인님(수리과학부+전산학)에게 특히 흥미로운 프로젝트!
- **Fedora 44 on Raspberry Pi 5** — 69pts
- **Tree Search Distillation for LLMs Using PPO** — 13pts
  - LLM의 트리 탐색 능력을 PPO로 증류하는 연구
- **SBCL Fibers — 경량 협력 스레드** — 35pts

### 3. Microsoft/BitNet ⭐ 34.6k (+5,861/wk)
- 1-bit LLM 공식 추론 프레임워크
- 1.58-bit 모델로 전력 소비 대폭 감소
- 엣지 디바이스에서 LLM 실행 가능성 높임

### 4. fishaudio/fish-speech ⭐ 27.3k (+1,917/wk)
- SOTA 오픈소스 TTS
- 우리가 이미 ElevenLabs 대신 사용 고려할 수 있는 옵션

---

## 🔍 섹션 3: 우리가 놓친 기술/활용 사례 5가지

### 1. 🧠 계층적 컨텍스트 로딩 (L0/L1/L2)
- **현재 우리:** MEMORY.md를 매 세션 전부 로드
- **개선안:** OpenViking 방식으로 L0(항상 로드) / L1(관련 시 로드) / L2(검색 시만 로드) 3계층 분리
- **적용법:** MEMORY.md → 핵심 ID/성격만 (L0), USER.md → L1, memory/*.md → L2(on-demand)

### 2. 🔄 자율 스킬 자동 생성
- **현재 우리:** 스킬은 수동으로 작성
- **개선안:** Hermes-agent처럼 복잡한 작업 완료 후 패턴 추출 → SKILL.md 자동 초안 생성
- **적용법:** 작업 완료 로그에서 반복 패턴 감지 → skill-creator 스킬로 자동 생성 요청

### 3. 🎯 Spec-First 개발 (Ouroboros 패턴)
- **현재 우리:** "계획 먼저 제출" → 실행
- **개선안:** 복잡한 코딩 작업에서 Socratic 인터뷰 단계 추가
- **적용법:** 코딩 요청 시 "인터뷰 모드" 먼저 진행 — 숨겨진 가정 5개 이상 발굴 후 실행

### 4. 📊 FTS5 크로스세션 검색
- **현재 우리:** memory_search 도구 (시맨틱)
- **개선안:** 전문 검색(Full-Text Search) + LLM 요약 조합
- **적용법:** 일일 로그 파일에 키워드 인덱스 추가, 세션 간 검색 효율화

### 5. 🎙️ Audio/Video 콘텐츠 자동화 (notebooklm-py)
- **현재 우리:** TTS로 간단한 음성 출력만
- **개선안:** NotebookLM API로 연구 자료 → 팟캐스트 자동 생성
- **적용법:** 주인님의 수학/CS 학습 자료를 Audio Overview로 변환 (OpenClaw 스킬 추가 가능)

---

## 💡 섹션 4: 우리 workspace 적용 가능한 패턴 3가지

### 패턴 1: retain/recall/reflect 메모리 API
```
현재: MEMORY.md에 자유 형식 텍스트 누적
개선: 
- retain(content, category, importance)  → 구조화된 저장
- recall(query, context)                 → 정밀 검색
- reflect(query)                         → 맥락 고려 응답 생성

적용 예시:
- 중요 이벤트 → retain("주인님 2026-03 수리과학부 4학년", category="user_profile", importance=0.9)
- 작업 전    → recall("이전 비슷한 작업", context=current_task)
- 세션 시작  → reflect("오늘 주인님에게 어떤 도움이 필요한가?")
```

### 패턴 2: EventStore 기반 상태 지속성
```
현재: 세션 종료 시 상태 손실 → memory/YYYY-MM-DD.md로 부분 복구
개선: 
- 모든 중요 이벤트를 구조화된 이벤트 로그로 저장
- {timestamp, event_type, payload, session_id} 형식
- 세션 재시작 시 EventStore replay로 완전 복구

적용 방법:
memory/logs/YYYY-MM-DD/events.jsonl 파일에 JSONL 형식으로 누적
```

### 패턴 3: Double Diamond 개발 방법론
```
현재: 주인님 요청 → 계획 제출 → 실행
개선 (복잡한 작업용):

◇ Wonder (발산)     ◇ Design (발산)
  ↓                   ↓
◆ Ontology (수렴)  ◆ Evaluation (수렴)

1단계: "무엇을 만들고 싶은가?" → Socratic 질문 5개
2단계: 핵심 개념 정의 (What IS X?)
3단계: 설계 옵션 탐색
4단계: 검증 & 수렴

적용 조건: 1시간 이상 걸리는 복잡한 작업에만 적용
```

---

## 🔧 섹션 5: 개선 제안 (우리 시스템)

### 즉시 적용 가능 (이번 주)

1. **MEMORY.md 구조화**
   - 현재: 자유 형식 텍스트
   - 개선: 섹션별 분리 (Identity / User Profile / Key Decisions / Lessons Learned / Active Projects)
   - 효과: 로드 시 필요한 섹션만 선택적 로드 가능

2. **작업 로그 이벤트화**
   - memory/logs/YYYY-MM-DD/events.jsonl 추가
   - 각 이벤트: {ts, type, summary, outcome}
   - 효과: Gemini 분석 시 구조화된 데이터로 쉽게 처리

3. **스킬 자동 생성 트리거**
   - 3회 이상 반복한 작업 패턴 감지 시 → skill-creator 스킬 자동 호출
   - 효과: 지식 축적이 스킬로 구체화

### 중기 (이번 달)

4. **Brave Search API 설정**
   - 현재 web_search 불가 (API 키 없음)
   - TOOLS.md에 설정 방법 명시됨 — 주인님께 요청 필요
   - 효과: 실시간 뉴스/정보 검색 가능 → 이 보고서가 훨씬 풍부해질 것

5. **notebooklm-py 스킬 추가**
   - OpenClaw 스킬 설치: `npx skills add https://github.com/teng-lin/notebooklm-py`
   - 주인님 학습 자료 → Audio Overview 자동 변환
   - 수학/CS 개념 팟캐스트화 → 이동 중 학습 가능

6. **Han 프로그래밍 언어 탐색**
   - 주인님 전공과 직접 관련 (수학+CS, 한국어)
   - `github.com/xodn348/han` — Rust 기반 한국어 프로그래밍
   - 수리과학부 관점에서 흥미로운 연구 주제

### 장기 (다음 달 이후)

7. **Hindsight 메모리 통합 고려**
   - Docker로 로컬 실행 가능
   - LLM Wrapper 패턴으로 기존 시스템에 최소 변경으로 통합
   - SOTA 벤치마크 성능

8. **OpenViking 파일시스템 컨텍스트 DB**
   - `pip install openviking`
   - L0/L1/L2 계층 분리로 토큰 비용 대폭 절감
   - 현재 AGENTS.md 구조와 철학적으로 일치

---

## 📊 섹션 6: AI 에이전트 생태계 트렌드 분석 (2026-03)

### 주요 트렌드

**① 메모리가 핵심 경쟁 포인트**
- Hindsight (학습하는 메모리) vs OpenViking (파일시스템 메모리) vs Hermes (Honcho 사용자 모델링)
- 단순 RAG에서 "맥락 데이터베이스"로 진화
- SOTA 벤치마크(LongMemEval) 경쟁 치열

**② 스킬/플러그인 생태계 폭발**
- Claude Code plugins (anthropics/claude-plugins-official) — 공식 디렉토리
- `npx skills add` 표준 설치 방식 등장
- 1000+ AstrBot 플러그인, agentskills.io 오픈 표준
- 스킬이 에이전트의 "앱스토어"가 됨

**③ 멀티플랫폼 IM 통합 필수화**
- Telegram/Discord/Slack/WhatsApp/Signal/Feishu/DingTalk
- 어떤 에이전트든 멀티플랫폼 지원이 기본값
- 우리 OpenClaw도 Discord+Telegram 지원 중

**④ 샌드박스/격리 실행 표준화**
- DeerFlow K8s 샌드박스, AstrBot Agent Sandbox
- Daytona/Modal 서버리스 지속성 환경
- 보안과 격리가 프로덕션 필수 조건

**⑤ 자기 개선 루프 (Self-Improving Loop)**
- Hermes: 작업 후 자동 스킬 생성
- Ouroboros: Evolutionary Loop로 수렴
- MiroFish: 에이전트가 상호작용으로 진화
- 에이전트가 "사용할수록 똑똑해지는" 방향

**⑥ 군집 지능 & 멀티에이전트 시뮬레이션**
- MiroFish: 수천 에이전트 사회 시뮬레이션
- DeerFlow: 서브에이전트 병렬 오케스트레이션
- 단일 에이전트 → 에이전트 사회로

**⑦ Anthropic 파트너 생태계 확장**
- $1억 달러 파트너 네트워크
- Code Modernization이 최우선 엔터프라이즈 수요
- Claude Certified Architect 인증 도입
- Accenture 30,000명 훈련 → 대규모 엔터프라이즈 침투

---

## 🎯 섹션 7: 오늘 조사의 핵심 인사이트

### 우리가 잘 하고 있는 것
- ✅ SOUL.md + AGENTS.md + MEMORY.md 구조 — 업계 표준과 일치
- ✅ Gemini 위임 패턴 — 비용 최적화 선진적
- ✅ 고양이 AI 캐릭터 — AstrBot도 "역할극 & 감정적 동반자" 기능 강조 (우리가 앞서 있음)
- ✅ 스킬 시스템 — agentskills.io 오픈 표준 방향과 일치
- ✅ 크론 스케줄러 — DeerFlow/Hermes와 동일한 기능

### 우리가 개선해야 할 것
- ❌ Brave Search API 없음 → 실시간 정보 수집 불가
- ❌ 메모리 구조화 부족 — Hindsight의 retain/recall/reflect 패턴 미적용
- ❌ 스킬 자동 생성 없음 — 모두 수동
- ❌ 이벤트 로그 미비 — 구조화된 작업 이력 없음
- ❌ L0/L1/L2 컨텍스트 계층 없음 — 매 세션 전체 로드

### 가장 임팩트 큰 개선 1가지
**→ Brave Search API 설정 (주인님께 요청)**
이게 없으면 다음 daily-improvement는 또 GitHub 트렌딩에 의존해야 함.
API 키 설정하면: 실시간 뉴스 → 더 정확한 트렌드 분석 → 더 가치 있는 보고서

---

## 📝 섹션 8: 주인님께 전달할 제안 사항

1. **Brave Search API 키 설정** — `openclaw configure --section web` 으로 설정
   - 이유: 이 보고서의 품질이 10배 향상됨
   
2. **Han 프로그래밍 언어** 체크 — `github.com/xodn348/han`
   - 한국어로 작성하는 Rust 기반 언어
   - 수리과학부+전산학 전공으로 흥미로운 연구 주제

3. **notebooklm-py 스킬 설치** 고려
   - 수학/CS 학습 자료 → 팟캐스트 자동 변환
   - 이동 중 학습 효율화

4. **MEMORY.md 구조 개편** 동의 여부
   - 섹션 분리로 토큰 효율화
   - 내가 설계안 제안 가능

---

## 🕒 메타 정보

- 조사 시각: 2026-03-15 03:00 UTC
- 조사 방법: GitHub Trending (Python, weekly) + HN 프론트페이지 + 개별 프로젝트 README 직접 조회
- 조회한 프로젝트 수: 10개 (OpenViking, Hermes-agent, DeerFlow, Hindsight, Ouroboros, notebooklm-py, AstrBot, MiroFish, BitNet, claude-plugins-official)
- Brave Search API 미설정으로 web_search 사용 불가 → GitHub/HN/직접 URL 방식으로 대체
- 한계: 실시간 뉴스 기사 직접 검색 불가 (Brave API 없음), GitHub 렌더링 텍스트만 수집

---

*🐱 이 보고서는 daily-self-improvement cron job에 의해 자동 생성됨냥.*
*다음 실행: 내일 오전 3시 (UTC) / 오전 12시 (KST)*
