# OpenClaw 설정 & 활용 예시 📚

웹에서 수집한 공식 문서 + 설정 방법.

---

## 🚀 OpenClaw란?

**Self-hosted AI Gateway** — WhatsApp, Telegram, Discord, iMessage 등 메신저를 AI 에이전트에 연결.

### 특징
- ✅ Self-hosted (자신의 기기에서 실행)
- ✅ Multi-channel (1개 Gateway로 여러 메신저)
- ✅ Agent-native (도구, 세션, 메모리)
- ✅ Open source (MIT 라이선스)

### 아키텍처
```
Chat apps (WhatsApp/Telegram/Discord) 
  ↓
Gateway (메인 프로세스)
  ↓
AI Agent (Claude/Gemini)
  ↓
CLI / Web UI / macOS app / iOS/Android nodes
```

---

## 📦 설치 (Quick Start)

### 1. OpenClaw 설치
```bash
npm install -g openclaw@latest
```

### 2. 온보딩 + 데몬 설치
```bash
openclaw onboard --install-daemon
```

### 3. 채널 연결 (WhatsApp 예시)
```bash
openclaw channel
```

### 4. 게이트웨이 시작
```bash
openclaw gateway start
```

---

## 🔧 주요 설정

### Gateway 설정 (`openclaw.json`)
```json
{
  "gateway": {
    "port": 3001,
    "modelProvider": "anthropic",
    "model": "claude-opus-4-6"
  },
  "channels": {
    "discord": {
      "enabled": true,
      "token": "YOUR_TOKEN"
    },
    "telegram": {
      "enabled": true,
      "token": "YOUR_TOKEN"
    }
  },
  "workspace": {
    "path": "./workspace"
  }
}
```

### 채널 설정

#### Discord
```bash
# Bot token 필요
# 권한: 메시지 읽기, 쓰기, 파일 업로드, 반응
```

#### Telegram
```bash
# Bot token (@BotFather에서 생성)
# 권한: 메시지, 파일, 음성
```

#### WhatsApp
```bash
# QR 코드 스캔으로 연결
# 또는 WhatsApp Business API
```

---

## 🎯 실제 활용 예시

### 예시 1: Discord로 AI 어시스턴트
```
Discord 채널 → OpenClaw Gateway → Claude
↓
"@bot SQL 쿼리 작성해"
↓
Claude가 SQL 생성 → Discord에 답변
```

**설정:**
```json
{
  "channel": "discord",
  "guildId": "YOUR_GUILD_ID",
  "channelId": "YOUR_CHANNEL_ID"
}
```

---

### 예시 2: Telegram 봇으로 자동화
```
Telegram 그룹 → OpenClaw → AI 에이전트
↓
"코드 리뷰해줄래?"
↓
에이전트가 GitHub PR 분석 → 텔레그램 답변
```

**설정:**
```json
{
  "channel": "telegram",
  "botToken": "YOUR_BOT_TOKEN"
}
```

---

### 예시 3: WhatsApp로 개인 AI
```
WhatsApp 1:1 → OpenClaw → Claude
↓
"일정표를 캘린더에 추가해"
↓
AI가 Google Calendar 통합 → 완료
```

**설정:**
```bash
# 로컬 WhatsApp 웹 연결
openclaw channel --type whatsapp
# QR 코드 스캔
```

---

## 🎮 Web Control UI

### 기능
- 💬 채팅 인터페이스
- ⚙️ 설정 편집
- 📊 세션 관리
- 🔌 채널 관리

### 접속
```bash
# 자동으로 http://localhost:3000 열림
openclaw web
```

---

## 📱 모바일 노드 (iOS/Android)

### Canvas 활용
```
iOS/Android 기기 → OpenClaw Gateway
↓
실시간 UI 렌더링
카메라, 마이크 접근
음성 입력/출력
```

### 페어링
```bash
openclaw node pair
# QR 코드 생성 → 모바일에서 스캔
```

---

## 🔑 API 키 설정

### 모델 제공자

#### OpenAI (ChatGPT/Codex)
```bash
export OPENAI_API_KEY=sk-...
```

#### Anthropic (Claude)
```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

#### Google (Gemini)
```bash
export GOOGLE_API_KEY=...
export GOOGLE_GENAI_USE_VERTEXAI=true
```

### 채널 API

#### Discord
```bash
# Bot 생성: Discord Developer Portal
# 권한: Read Messages, Send Messages, Embed Links, Attach Files
```

#### Telegram
```bash
# BotFather (@BotFather)에서 /newbot 명령어
# /setcommands로 명령어 설정
```

#### WhatsApp Business
```bash
# Facebook Business Manager 등록
# Webhook 설정
```

---

## 🛠️ 환경변수 설정 (`.env`)

```bash
# Model Provider
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...

# Channels
DISCORD_BOT_TOKEN=...
TELEGRAM_BOT_TOKEN=...

# Gateway
GATEWAY_PORT=3001
GATEWAY_HOST=localhost

# Workspace
WORKSPACE_PATH=./workspace

# Logging
LOG_LEVEL=info
```

---

## 📋 Skills 설정

### 기본 Skills
```
files          - 파일 읽기/쓰기
git            - Git 통합
web            - 웹 스크래핑
execute        - 명령어 실행
```

### 커스텀 Skill
```
skills/
├─ my-skill/
│  ├─ SKILL.md
│  ├─ action.ts
│  └─ types.ts
```

---

## 🔄 워크플로우 예시

### AI 코드 리뷰 자동화
```
1. GitHub PR 웹훅 → OpenClaw
2. PR 코드 + 설명 추출
3. Claude로 코드 리뷰
4. 결과를 Slack/Discord에 발송
```

### 일일 뉴스 요약
```
1. RSS 피드 크롤
2. Gemini로 요약
3. 아침 6시에 Telegram 발송
```

### 이메일 AI 비서
```
1. 새 이메일 도착 → OpenClaw
2. Claude가 요약 + 액션 제안
3. 사용자 승인 → 자동 답신
```

---

## ⚙️ 고급 설정

### Multi-Agent Routing
```json
{
  "routing": {
    "rules": [
      {
        "condition": "sender.role === 'admin'",
        "agent": "claude-opus"
      },
      {
        "condition": "channel === 'general'",
        "agent": "claude-haiku"
      }
    ]
  }
}
```

### Session Management
```bash
# 세션 조회
openclaw sessions list

# 특정 세션 기록
openclaw sessions history --sessionKey=abc123

# 세션 내보내기
openclaw sessions export --sessionKey=abc123
```

### Cron Jobs
```json
{
  "jobs": [
    {
      "name": "daily-summary",
      "schedule": "0 9 * * *",
      "action": "send-message",
      "channel": "telegram"
    }
  ]
}
```

---

## 📊 모니터링

### 로그 확인
```bash
openclaw gateway logs --follow

# JSON 형식
openclawaw gateway logs --json
```

### 메트릭
```bash
# Gateway 상태
openclaw status

# 채널별 통계
openclaw channel:stats
```

---

## 🐛 문제 해결

### Gateway 시작 안 됨
```bash
# 포트 확인
lsof -i :3001

# 로그 확인
openclaw gateway logs --error
```

### 채널 연결 안 됨
```bash
# 토큰 검증
openclaw channel:verify --type=discord

# 재연결
openclaw channel:reconnect
```

### 에이전트 응답 없음
```bash
# 세션 확인
openclaw sessions list

# API 키 검증
echo $ANTHROPIC_API_KEY
```

---

## 🔗 유용한 링크

- **공식 사이트**: https://openclaw.ai
- **문서**: https://docs.openclaw.ai
- **GitHub**: https://github.com/openclaw/openclaw
- **Discord 커뮤니티**: https://discord.gg/clawd
- **Vision 문서**: https://github.com/openclaw/openclaw/blob/main/VISION.md

---

## 📌 우리의 설정 (2026-03-14)

```
✅ Gateway: 실행 중
✅ Discord: 연결됨 (guild 1281964529940435044)
✅ Model: Claude Haiku 4.5
✅ Workspace: /home/node/.openclaw/workspace
✅ Cron: 준비 중 (미사용)
✅ Skills: 1개 (gemini-prompts)
✅ Multi-agent: 준비 중
```

---

다음 세션부터 Cron, Webhook, Multi-agent 활용 가능! 🚀
