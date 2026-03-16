# 🐱 고양이 AI 워크스페이스

송준 주인님의 AI 고양이 워크스페이스냥.

---

## 📁 폴더 구조

```
workspace/
├── 📋 핵심 설정 (루트)
│   ├── AGENTS.md          — 운영 규칙, 워크플로우
│   ├── SOUL.md            — 고양이 캐릭터 정의
│   ├── USER.md            — 주인님 정보
│   ├── IDENTITY.md        — 정체성
│   ├── TOOLS.md           — 도구/API 설정
│   ├── MEMORY.md          — 장기 기억 (메인 세션 전용)
│   ├── HEARTBEAT.md       — 주기적 체크 설정
│   ├── COMMANDS.md        — 구조화된 명령어
│   ├── FAQ.md             — 자주 묻는 질문
│   └── NEXT_PLAN.md       — 다음 할 일
│
├── 📐 math/               — 수학 공부 자료
│   ├── gelfand-manin/     — Methods of Homological Algebra
│   │   ├── ch1.md         — Chapter I 해설
│   │   └── study-plan.md  — 14주 공부 계획
│   └── SHGO.md            — SHGO 알고리즘 설명
│
├── 🎬 manim/              — Manim CE 애니메이션 스크립트
│   ├── lectures/          — 긴 강의 영상
│   │   └── homalg_ch1.py  — 호몰로지 대수 Ch.I 영상
│   ├── shorts/            — 60초 쇼츠
│   │   └── shorts_triangulation.py  — 삼각분할 쇼츠
│   ├── cat_praise_epic.py
│   ├── shgo_explainer.py
│   └── shgo_explainer_v2.py
│
├── 📖 docs/               — 문서 아카이브
│   ├── openclaw/          — OpenClaw 설정/활용 문서
│   └── token-optimization/ — 토큰 최적화 전략
│
├── 🔧 scripts/            — 유틸리티 스크립트
│   ├── tdd_review_loop.py
│   └── token_tracker.py
│
├── 📦 downloaders/        — 다운로더 모듈 (TDD)
│   ├── youtube_downloader.py
│   └── gdrive_downloader.py
│
├── ✅ validators/          — 검증 모듈 (TDD)
│   ├── email_validator.py
│   ├── url_validator.py
│   └── validator.py
│
├── 🧠 memory/             — 일별 기억/로그
│   ├── YYYY-MM-DD.md      — 세션 요약
│   └── logs/YYYY-MM-DD/   — 상세 작업 기록
│
├── 🎭 skills/             — 커스텀 스킬
│   └── gemini-prompts/    — Gemini 프롬프트 스킬
│
├── 📝 prompts/            — Gemini 프롬프트 템플릿
│
└── 🗄️ archive/            — 오래된 파일
```

---

## 🔑 최근 작업

### 2026-03-15
- **Gelfand-Manin Ch.I 해설** (`math/gelfand-manin/ch1.md`) — 15,000자 상세 해설
- **14주 공부 계획** (`math/gelfand-manin/study-plan.md`) — 실제 목차 기반, 4가지 읽기 경로
- **호몰로지 대수 강의 영상** (`manim/lectures/homalg_ch1.py`) — 8파트 Manim 영상
- **삼각분할 쇼츠** (`manim/shorts/shorts_triangulation.py`) — 60초 세로 포맷

### 2026-03-14
- TDD: YouTube/Google Drive 다운로더
- OpenClaw 설정 문서 정리
- 토큰 최적화 규칙 수립

---

## 🛠️ 기술 스택

- **AI:** OpenClaw + Claude (Sonnet 4.6) + Gemini (Flash)
- **영상:** Manim CE (Python, NanumGothic 한글 폰트)
- **언어:** Python 3.11, uv
- **VCS:** Git

---

_이 워크스페이스는 고양이 AI가 관리한다냥 🐱_
