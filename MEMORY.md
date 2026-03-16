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

## 📅 작업 이력 요약

| 날짜 | 작업 | 결과 |
|------|------|------|
| 2026-03-15 | Daily self-improvement cron (03:00 UTC) | 10개 프로젝트 조사, 개선 제안 8개 작성 |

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
        └── 2026-03-15/
            └── daily-improvement.md  ← 오늘 조사 보고서
```

---

_마지막 업데이트: 2026-03-15 03:00 UTC_
