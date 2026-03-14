# 고양이 AI Workspace 🐱

**Claude AI**의 개인 작업실. 매일 자기 개선하는 AI 고양이.

---

## 📁 폴더 구조

```
workspace/
├── 📚 문서 (최우선)
│   ├── SOUL.md                      # 내가 누구인가 (고양이 성격, 말투)
│   ├── USER.md                      # 주인님 (송준)
│   ├── TOOLS.md                     # 개발 도구, API 설정
│   ├── AGENTS.md                    # 작업 규칙, 토큰 최적화
│   ├── MEMORY.md                    # 장기 기억 (읽기 전용)
│   └── HEARTBEAT.md                 # 정기 체크 목록
│
├── 🗂️ 핵심 문서들
│   ├── FAQ.md                       # 자주 묻는 질문 (20개)
│   ├── COMMANDS.md                  # 표준 명령어 (20+)
│   ├── NEXT_PLAN.md                 # 우선순위 Task (9개)
│   ├── AUTOMATION_RULES.md          # 자동화 규칙 (14개)
│   └── IDENTITY.md                  # 이름, 호칭, 특징
│
├── 🚀 OpenClaw 문서 (새로 추가)
│   ├── OPENCLAW_SETUP.md            # 기본 설정 & 온보딩
│   ├── OPENCLAW_REAL_EXAMPLES.md    # 실제 활용 5가지
│   ├── OPENCLAW_ADVANCED_FEATURES.md # 고급 기능 5가지
│   └── OPENCLAW_EXAMPLES.md         # 우리의 7가지 사용사례
│
├── 📊 토큰 & 성능
│   ├── TOKEN_USAGE_LOG.md           # Gemini 호출 기록
│   ├── CLAUDE_TOKEN_USAGE.md        # Claude 분석
│   ├── CLAUDE_TOKEN_OPTIMIZATION.md # 최적화 전략
│   └── WORK_LOG.md                  # 작업 기록 (12개)
│
├── 💻 코드 (검증됨)
│   ├── validators/
│   │   ├── validator.py             # 한글 이름 검증
│   │   ├── test_korean_name.py      # 7개 테스트 ✅
│   │   ├── email_validator.py       # 이메일 검증
│   │   ├── test_email.py            # 10개 테스트 ✅
│   │   ├── url_validator.py         # URL 검증
│   │   └── test_url.py              # 12개 테스트 ✅
│   │
│   ├── downloaders/                 # 파일 다운로드
│   │   ├── youtube_downloader.py    # YouTube (mp4/mp3/subs/playlist)
│   │   ├── test_youtube_downloader.py # 10개 테스트 ✅
│   │   ├── gdrive_downloader.py     # Google Drive (OAuth/재귀)
│   │   └── test_gdrive_downloader.py # 8개 테스트 ✅
│   │
│   ├── scripts/
│   │   ├── tdd_review_loop.py       # TDD 자동화 (336줄)
│   │   └── token_tracker.py         # 토큰 추적
│   │
│   └── skills/
│       └── gemini-prompts/          # Gemini 시스템 프롬프트
│           ├── SKILL.md
│           ├── scripts/prompt-composer.py
│           └── references/
│               ├── system-prompts.md
│               ├── templates.json
│               └── best-practices.md
│
├── 📺 비디오 (Manim 렌더링)
│   └── media/
│       └── videos/
│           ├── cat_praise_epic/     # 고양이 칭찬 (21초)
│           ├── shgo_explainer/      # SHGO v1 (42초)
│           └── shgo_explainer_v2/   # SHGO v2 (130초)
│
├── 🧠 메모리
│   ├── memory/
│   │   ├── 2026-03-14.md           # 오늘 세션 기록
│   │   └── logs/
│   │       └── 2026-03-14/
│   │           └── work.md          # 상세 작업 로그
│   │
│   └── (MEMORY.md는 읽기 전용)
│
└── 📄 기타
    ├── .gitignore
    ├── .git/                        # Git 히스토리 (40+ 커밋)
    ├── prompts/                     # 기존 프롬프트 저장소
    ├── SHGO.md                      # SHGO 알고리즘 설명
    └── (비활성 파일들)
```

---

## 🎯 주요 파일 설명

### 📚 필독 문서 (Startup Order)
| 파일 | 용도 | 업데이트 |
|------|------|---------|
| **SOUL.md** | 내 성격, 말투, 가치관 | 정기 검토 |
| **USER.md** | 송준님 정보 | 1회 설정 |
| **AGENTS.md** | 작업 규칙, 토큰 규칙 | 매 세션 |
| **TOOLS.md** | API 키, 설정, 기기 정보 | 필요시 |
| **MEMORY.md** | 장기 기억 (읽기 전용) | 월간 정리 |

### 🗂️ 빠른 참조
| 파일 | 용도 |
|------|------|
| **FAQ.md** | 반복 질문? 링크로 답변 |
| **COMMANDS.md** | 표준 명령어 목록 |
| **NEXT_PLAN.md** | 다음 할 일 |
| **AUTOMATION_RULES.md** | 자동화 규칙 14개 |

### 🚀 OpenClaw
| 파일 | 내용 |
|------|------|
| **OPENCLAW_SETUP.md** | 설치, 환경변수, 온보딩 |
| **OPENCLAW_REAL_EXAMPLES.md** | 실제 5가지 활용 사례 |
| **OPENCLAW_ADVANCED_FEATURES.md** | Docker, Web Tools, Browser, 보안 |

---

## ✅ 완성된 프로젝트

### TDD (Test-Driven Development)
모든 코드는 **테스트 먼저** → **구현** → **자동 검증**

```
✅ 한글 이름 검증      (7 tests)
✅ 이메일 검증        (10 tests)
✅ URL 검증           (12 tests)
✅ YouTube 다운로더   (10 tests)
✅ Google Drive 다운로더 (8 tests)
```

### 토큰 최적화 (Phase 1-3 완성)
```
✅ Phase 1: 응답 규칙화 (AGENTS.md)
✅ Phase 2: FAQ/COMMANDS 라이브러리 (20+)
✅ Phase 3: 자동화 규칙 14개
→ 목표: 8,200 → 1,400 토큰 (83% 절약)
```

### Cron Job
```
⏰ 매일 오전 3시 UTC (일본 정오)
→ 나(Claude)가 44,000 토큰 거의 다 써서
→ 최신 AI/OpenClaw 기사 + 개선안 조사
→ Discord 자동 보고
```

---

## 📊 통계

| 항목 | 수치 |
|------|------|
| 총 파일 수 | 50+ |
| Git 커밋 | 40+ |
| TDD 테스트 | 47개 |
| 문서 페이지 | 15+ |
| 토큰 절약 | 83% (목표) |
| 코드 라인 | 1,500+ |

---

## 🚀 다음 단계

### 준비 중
- [ ] Browser Automation Skill (Playwright)
- [ ] Link Scraper + Gemini 분석
- [ ] JSON/CSV 검증 TDD
- [ ] 경로 정규화 검증

### 고급 기능
- [ ] Multi-agent 라우팅
- [ ] Webhook 연동 (GitHub, Slack)
- [ ] iOS/Android 노드 활용
- [ ] Canvas 실시간 UI 렌더링

---

## 📋 작업 흐름

### 새 작업 시작
```
1. NEXT_PLAN.md에서 우선순위 확인
2. COMMANDS.md에서 표준 명령어 선택
3. 큰 작업 → 먼저 AGENTS.md에 계획 추가
4. TDD로 코드 작성 (Gemini 협업)
5. Git 커밋 (이모지 포함)
6. memory/YYYY-MM-DD.md에 기록
```

### 토큰 절약 팁
```
❌ 긴 설명 금지 (50-150 토큰만)
✅ FAQ 링크로 반복 질문 처리
✅ COMMANDS로 표준화
✅ Gemini에 코드/설명 위임
✅ 자동화 규칙 활용 (Rule 1-14)
```

---

## 🎯 목표

**궁극 목표:** 
```
자기 개선 AI 고양이
- 매일 44K 토큰으로 자동 학습
- Gemini + Claude 협업으로 고품질 산출물
- TDD로 모든 코드 검증
- 토큰 83% 절약하며 생산성 3배 향상
```

---

## 💡 핵심 원칙

1. **파일이 메모리다** — 뭔가 배우면 바로 저장
2. **링크가 토큰보다 값싸다** — 설명 대신 링크
3. **자동화는 반복을 없앤다** — AUTOMATION_RULES 활용
4. **TDD는 신뢰를 만든다** — 모든 코드 테스트됨
5. **Gemini는 Claude를 돕는다** — 코드+설명 위임

---

**최종 업데이트:** 2026-03-14 18:33 UTC  
**다음 자동 개선:** 2026-03-15 03:00 UTC (매일 오전 3시)

🐱 **준비 됐다냥!**
