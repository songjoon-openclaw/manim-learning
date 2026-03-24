# OpenClaw Workspace 🐱

주인님의 OpenClaw AI 어시스턴트 환경 설정 저장소입니다.

## 📋 목차
1. [환경 개요](#-환경-개요)
2. [설치 가이드](#-설치-가이드)
3. [설정 복구](#-설정-복구)
4. [API 키 설정](#-api-키-설정)
5. [모델 설정](#-모델-설정)
6. [트러블슈팅](#-트러블슈팅)

---

## 🎯 환경 개요

| 항목 | 설명 |
|------|------|
| **OS** | Linux (Ubuntu 22.04+) |
| **Python** | Python 3.11 (system) - pip 없음 |
| **Package Manager** | `uv` (astral.sh) 권장 |
| **AI Platform** | OpenClaw |
| **Primary Models** | Anthropic Claude, Ollama Cloud (Kimi, Qwen, DeepSeek 등) |

---

## 🚀 설치 가이드

### 1. OpenClaw CLI 설치
```bash
# pip 대신 uv 사용 (권장)
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"

# OpenClaw 설치
curl -fsSL https://openclaw.sh/install.sh | bash
```

### 2. 환경 설정 복원
```bash
# 이 저장소 클론
git clone <repository-url>
cd <workspace-dir>

# OpenClaw CLI 초기화
openclaw onboard

# 설정 파일 복원 (아래 참고)
```

### 3. uv 설치 (패키지 관리용)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source ~/.bashrc  # 또는 source ~/.zshrc

# 패키지 설치 예시
uv run --with manim python script.py
```

---

## 🔧 설정 복구

### OpenClaw 기본 설정

```bash
# .openclaw 디렉토리 생성
mkdir -p ~/.openclaw/agents/main/agent

# 템플릿에서 설정 복원
cp config/openclaw-config-backup.json ~/.openclaw/openclaw.json
cp config/models-backup.json ~/.openclaw/agents/main/agent/models.json

# 🔴 중요: API 키를 실제 키로 교체해야 함!
# 아래 "API 키 설정" 항목 참조
```

### Google Cloud OAuth 설정 (Gemini)

```bash
# 1. gcloud CLI 설치
curl https://sdk.cloud.google.com | bash

# 2. OAuth 로그인
~/google-cloud-sdk/bin/gcloud auth application-default login

# 3. 환경변수 설정 (shell config에 추가)
export PATH="$HOME/google-cloud-sdk/bin:$PATH"
export GOOGLE_GENAI_USE_VERTEXAI=true
export GOOGLE_CLOUD_PROJECT=gcallog
export GOOGLE_CLOUD_LOCATION=us-central1
```

---

## 🔑 API 키 설정

> ⚠️ **주의**: `config/` 폴더의 템플릿 파일에는 `[REDACTED]` 표시가 있습니다. 실제 키로 교체하세요.

### 1. Ollama Cloud API 키
파일: `~/.openclaw/openclaw.json`

```json
{
  "providers": {
    "ollama-cloud": {
      "baseUrl": "https://ollama.com/v1",
      "apiKey": "YOUR_ACTUAL_OLLAMA_API_KEY_HERE",
      ...
    }
  }
}
```

### 2. Gemini API 키 (Web Search용)
파일: `~/.openclaw/openclaw.json`

```json
{
  "tools": {
    "web": {
      "search": {
        "enabled": true,
        "provider": "gemini",
        "gemini": {
          "apiKey": "YOUR_GEMINI_API_KEY"
        }
      }
    }
  }
}
```

### 3. Discord/Telegram Bot Token
파일: `~/.openclaw/openclaw.json`

```json
{
  "channels": {
    "discord": {
      "token": "YOUR_DISCORD_BOT_TOKEN"
    },
    "telegram": {
      "botToken": "YOUR_TELEGRAM_BOT_TOKEN"
    }
  }
}
```

---

## 🎯 모델 설정

### 기본 모델 (기본값)

| 용도 | 모델 |
|------|------|
| **Primary** | `anthropic/claude-sonnet-4-6` |
| **Subagents** | `ollama-cloud/kimi-k2.5` (fallback: deepseek-v3.2, qwen3-next:80b, minimax-m2.5) |

### 사용 가능한 모델 목록

**Ollama Cloud:**
- `kimi-k2.5` - 멀티모달 에이전트 ⭐
- `deepseek-v3.2` - 추론 강함
- `qwen3-coder:480b` - 코딩 특화
- `qwen3-vl:235b` - 비전
- `minimax-m2.7` - 가벼운 작업
- `glm-5` - 깊은 추론
- `gemma3:27b` - Google 비전 모델

**Anthropic (유료, 제한적 사용):**
- `claude-sonnet-4-6` - 기본 추천
- `claude-opus-4-6` - 최고급 추론
- `claude-haiku-4-5` - 빠른 응답

---

## 🔧 트러블슈팅

### pip not found
```bash
# 시스템 Python에 pip 미설치됨
# 해결: uv 사용 (권장) 또는 pip 수동 설치

# 옵션 1: uv 사용 ✅
curl -LsSf https://astral.sh/uv/install.sh | sh
uv run --with <package> python script.py

# 옵션 2: pip 설치
sudo apt install python3-pip
```

### Gateway 연결 실패
```bash
# Gateway 확인
openclaw gateway status

# 재시작
openclaw gateway restart
```

### 모델 응답 없음 (429 에러)
- Ollama Cloud 할당량 확인
- 모델 fallback 대기열 변경: `kimi` → `minimax` → `nemotron-nano`

### Gemini 인증 실패
```bash
# 인증 상태 확인
gcloud auth application-default print-access-token

# 재인증
gcloud auth application-default login
```

---

## 📝 파일 구조

```
.
├── .gitignore                    # 민감 파일 제외
├── README.md                     # 이 파일
├── requirements.txt              # Python 패키지 목록
├── config/
│   ├── openclaw-config-backup.json   # OpenClaw 설정 템플릿
│   └── models-backup.json            # 모델 설정 템플릿
└── memory/                       # 세션 기록 (자동 생성)
```

---

## 🔐 보안 주의사항

- **절대 Git에 커밋하지 마세요:**
  - `~/.openclaw/openclaw.json` (실제 설정)
  - API 키, 토큰, 인증서
  - `.env` 파일

- **템플릿 파일만 커밋:**
  - `config/*.json` (API 키가 `[REDACTED]`로 표시됨)

- **API 키 관리:**
  - Private 저장소 권장
  - 필요시 `.env` 파일 `.gitignore` 처리

---

_고양이 AI가 관리하는 워크스페이스입니다. 🐱_
