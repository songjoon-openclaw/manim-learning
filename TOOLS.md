# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

## Video Rendering (Korean)

- Default Korean subtitle/font policy: always render with a Korean-capable font to avoid tofu/mojibake.
- Preferred font: `Noto Sans CJK KR`.
- FFmpeg subtitles filter default:
  - `subtitles=<file.srt>:charenc=UTF-8:force_style='FontName=Noto Sans CJK KR'`
- If `FontName` lookup fails, use explicit `fontfile=/path/to/NotoSansCJK-Regular.ttc`.
- Ensure host has Korean fonts installed (e.g., `fonts-noto-cjk`).

## API Keys & Credentials

### 🔍 검색 API

**Tavily Search API** ✅
```
API Key: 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
용도: 정확한 웹 검색 + 자동 요약
상태: 보유 중, 메모리에 기록됨
사용: Python Tavily Client 또는 web_search() 함수
```

**Tavily Search API** ✅ (primary for web search)
```
API Key: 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
용도: 웹 검색 ( Gemini quota 초과 시 백업 )
상태: 2026-03-24 기준 정상 작동 확인
사용: Python Tavily Client 또는 web_search() 함수
```

**Brave Search API** ❌
```
상태: 아직 미설정
설정 방법: openclaw configure --section web
필요: API 키 획득 (brave.com/search/api/)
```

---

### 🤖 GitHub

**GitHub PAT** ✅
```
Token: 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
계정: songjoon
용도: GitHub 레포지토리 생성, push, PR 등
상태: 2026-03-25 등록 완료
```

---

### 🤖 Google Cloud OAuth Setup (Gemini)

**프로젝트 정보:**
- 프로젝트 ID: `gcallog`
- 프로젝트 번호: `142264934668`
- 리전: `us-central1`

**초기 설정:**
```bash
# 1. gcloud CLI 설치
curl https://sdk.cloud.google.com | bash

# 2. OAuth 로그인 (브라우저에서 Google 계정으로 로그인)
/home/node/google-cloud-sdk/bin/gcloud auth application-default login

# 3. 환경변수 설정 (shell config에 추가)
export PATH="/home/node/google-cloud-sdk/bin:$PATH"
export GOOGLE_GENAI_USE_VERTEXAI=true
export GOOGLE_CLOUD_PROJECT=gcallog
export GOOGLE_CLOUD_LOCATION=us-central1
```

**gemini-cli 설정:**
- 파일: `~/.gemini/settings.json`
- 내용:
```json
{
  "default": {
    "auth_method": "vertexai",
    "project_id": "gcallog",
    "location": "us-central1"
  }
}
```

**주의사항:**
- 자격증명 파일(`application_default_credentials.json`)은 **절대 Git에 올리지 말 것**
- Private 레포에만 민감한 정보 저장
- OAuth 토큰은 Google Cloud 계정 보안과 직결됨

## Gemini API Models (Google Cloud Vertex AI 공식 기준, 2026-03-14)

### 📊 정식 버전 Gemini 모델 (Production Ready)

| 모델명 | 컨텍스트 | 특징 | 추천 용도 |
|--------|---------|------|---------|
| **Gemini 3 Pro** | 1M | 복잡한 추론, 에이전트 최적화 | 복잡한 코딩, 에이전트 워크플로우 |
| **Gemini 2.5 Pro** | 100K | 고성능, 적응형 사고 | 복잡한 문제 해결 |
| **Gemini 2.5 Flash** ⭐ | 1M | 빠르고 효율적 | **대다수 일반 작업 추천** |
| **Gemini 2.5 Flash Image** | - | 이미지 생성/수정 | 크리에이티브 워크플로우 |
| **Gemini 2.5 Flash-Lite** | 1M | 경량, 비용 효율 | 대규모 확장성 작업 |
| **Gemini 2.0 Flash** | 1M | 범용 멀티모달 | 일반 텍스트/이미지 작업 |
| **Gemini 2.0 Flash-Lite** | 128K | 초경량, 최소 비용 | 속도/가격 최우선 |

### 🔬 프리뷰 버전

| 모델명 | 특징 |
|--------|------|
| **Gemini 3 Pro Image** | 이미지 생성 (추론 강화) |
| **Gemini 2.5 Flash Live API** | 실시간 오디오 스트리밍 (24개 언어, 30개 HD 음성) |

### 🌍 언어 지원

- **모든 Gemini 모델:** 140개 이상 언어 지원 ✅
- **한국어:** 완벽히 지원됨 ✅
- **한글 능력:** 매우 우수함

### Fallback 전략 (토큰 부족/에러 시)

**자동 모델 전환 순서냥:**
```
1차 시도: gemini-2.5-flash (⭐ 가장 추천, 1M 컨텍스트)
   ↓ (토큰 부족 → 429 에러)
2차 시도: gemini-2.5-flash-lite (경량, 1M 컨텍스트)
   ↓ (여전히 부족)
3차 시도: gemini-2.0-flash-lite (초경량, 128K)
   ↓ (모두 부족)
→ 주인님께 "토큰 다 썼냥" 보고
```

**적용 규칙:**
- 항상 Flash 계열 모델부터 시도 (Pro는 할당량 부족)
- 429 에러면 자동으로 다음 모델로 전환
- 모두 실패하면 작업 중단 + 보고

### 주의사항
- **Flash 모델 우선:** Pro/Premium은 할당량 없으므로 사용 금지냥
- **토큰 한도:** 모델마다 다름 (1M ~ 128K)
- **API 할당량:** Free Tier는 일일/월간 제한이 있음냥
- **지원 리전:** us-central1, asia-northeast1(서울), europe-west1 등

## Manim Rendering (Korean)

- exec 세션이 매번 리셋되므로 렌더 전 매번 폰트 설치 + uv 설치를 한 번에 처리해야 함.
- 한글 폰트: `NanumGothic` (Google Fonts에서 직접 다운로드)
  - 설치 위치: `/home/node/.local/share/fonts/nanum/NanumGothic.ttf`
  - 다운로드 URL: `https://github.com/google/fonts/raw/main/ofl/nanumgothic/NanumGothic-Regular.ttf`
- manim 실행기: `uv` (astral.sh 설치) — pip/manim 직접 설치 불가 환경
- `uv` 설치 위치: `/home/node/.local/bin/uv` (매 세션 재설치 필요)
- 필수 시스템 패키지: `libpango1.0-dev`, `python3-dev` (root 권한으로 apt 설치, 이미 설치됨)
- **렌더 전 필수 실행 순서 (한 셸 세션에서):**
  1. NanumGothic 폰트 다운로드 및 `fc-cache` 실행
  2. `curl -LsSf https://astral.sh/uv/install.sh | sh`
  3. `export PATH="$HOME/.local/bin:$PATH"`
  4. `uv run --with manim manim <file.py> <ClassName> -ql --media_dir media`
- manim 파이썬 코드에서 한글 텍스트: `Text("...", font="NanumGothic")` + `register_font` 사용

## Gemini 2차 검증 템플릿

복잡 작업 검증용 기본 프롬프트:

```bash
gemini --model=gemini-2.5-flash "다음 결과물을 검토해줘.
목표: 오류/누락/과잉만 지적.
출력: 1) 치명 오류 2) 권장 수정 3) 그대로 써도 되는지 verdict"
```

원칙:
- Gemini는 2차 검증자 (최종 결정은 내가 함)
- 검증 결과는 요약해서 반영
- 불필요한 재생성 루프 금지

## 승인/권한 이슈 체크리스트

1. exec 거부 시 `ask/security/elevated` 설정 확인
2. `tools.exec.ask` / `tools.exec.security` / `tools.elevated.allowFrom` 점검
3. 필요 시 `gateway config.schema.lookup` 후 `config.patch`
4. 변경 후 gateway 재시작 상태 확인
5. 동일 명령 재시도

---

## 📊 Stock Trading AI Tools (2026-03-18)

### CachedDataCollector
**Purpose:** Fast multi-symbol data downloads with local caching

**Key Features:**
- Vectorized operations (pandas) — 13x faster than loops
- Local disk caching — reduces API calls by 10x+
- Multi-symbol batch downloads
- Automatic cache invalidation

**Usage:**
```python
from cached_collector import CachedDataCollector

collector = CachedDataCollector(cache_dir="~/.openclaw/cache/stocks")
data = collector.download(symbols=["AAPL", "GOOGL", "MSFT"], period="5y")
```

**Performance:**
- 5-year backtest: +27.43% return
- Data caching: 13x speed improvement
- Memory efficient for large datasets

---

## 🎫 Ollama Token Tracker (2026-03-18)

### Current Status
- **Tier:** Pro ($20/month)
- **Weekly Limit:** 50M tokens
- **Reset:** Weekly

### Model Efficiency Guide
**Token-heavy (use sparingly):**
| Model | Use Case |
|-------|----------|
| qwen3-coder:480b | Complex coding |
| glm-5 | Deep analysis |
| kimi-k2.5 | Reasoning tasks |

**Token-efficient (preferred):**
| Model | Use Case |
|-------|----------|
| nemotron-3-nano | Quick tasks ⭐ |
| minimax-m2.5 | General work ⭐ |

### Monitoring
```bash
# Check current usage (if available)
curl -s https://ollama.cloud/api/usage | jq
```

---

Add whatever helps you do your job. This is your cheat cheat.
