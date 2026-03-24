# 🔐 Token Vault

API 키 및 인증 토큰 관리

## ⚠️ 보안 주의

이 디렉토리의 **실제 토큰 값은 git에 올리지 않음**

## 관리 중인 토큰 목록

| 서비스 | 파일 | 상태 | 용도 |
|--------|------|------|------|
| Tavily Search | `tavily.json` | ✅ 보유 | 웹 검색 |
| Google Gemini | `gemini.json` | ✅ 보유 | Vertex AI 검색 |
| Ollama Cloud | `ollama.json` | ✅ 보유 | 로컬 LLM |
| Discord Bot | `discord.json` | ✅ 보유 | Discord 연동 |
| Telegram Bot | `telegram.json` | ✅ 보유 | Telegram 연동 |

## 파일 형식

각 파일은 다음 형식을 따름:

```json
{
  "service": "Service Name",
  "key_name": "API_KEY_NAME",
  "key_prefix": "tvly-dev-",
  "has_key": true,
  "last_updated": "2026-03-24",
  "notes": "Optional notes"
}
```

**실제 키 값은 저장하지 않음!**

## 복구 방법

토큰을 잃어버린 경우:

1. **환경 변수 확인**: `env | grep -i token`
2. **OpenClaw 설정**: `~/.openclaw/openclaw.json` (마스킹됨)
3. **재발급**:
   - Tavily: <https://tavily.com>
   - Gemini: Google Cloud Console
   - Ollama: <https://ollama.com/settings>

## 템플릿 생성

새 토큰 추가 시 `template.json`을 복사하여 사용:

```bash
cp config/tokens/template.json config/tokens/new-service.json
```

