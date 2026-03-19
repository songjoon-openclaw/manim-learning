# Ollama Token Tracker Skill

## 🎉 완성!

Ollama Cloud 토큰 사용량을 추적하는 스킬이 준비되었습니다!

## 📁 생성된 파일

| 파일 | 설명 |
|------|------|
| `token_tracker.py` | 메인 Python 모듈 |
| `token_tracker_wrapper.sh` | 실행 래퍼 |
| `SKILL.md` | 사용 가이드 |

## 🚀 사용 방법

### 기본 사용법
```bash
cd /home/node/.openclaw/workspace/tools/ollama_token_tracker
./token_tracker_wrapper.sh
```

### 명령어 옵션

```bash
# 전체 요약 보기
./token_tracker_wrapper.sh

# 오늘 사용량
./token_tracker_wrapper.sh --today

# 이번 주 사용량
./token_tracker_wrapper.sh --week

# 이번 달 사용량
./token_tracker_wrapper.sh --month

# 현재 세션
./token_tracker_wrapper.sh --session

# 모델별 분석
./token_tracker_wrapper.sh --models

# 토큰 추정
./token_tracker_wrapper.sh --estimate "Your text here"

# 수동 로깅
./token_tracker_wrapper.sh --log "ollama-cloud/kimi-k2.5" 1000 500
```

## 📊 추적 기능

- ✅ **세션별 추적**: 현재 세션 사용량
- ✅ **일별 추적**: 오늘 사용량
- ✅ **주별 추적**: 최근 7일
- ✅ **월별 추적**: 이번 달
- ✅ **모델별 분석**: 각 모델별 사용량
- ✅ **토큰 추정**: 텍스트 길이로 토큰 수 추정
- ✅ **자동 저장**: `~/.openclaw/data/ollama_token_usage.json`

## 💡 사용 예시

### 토큰 추정
```bash
$ ./token_tracker_wrapper.sh --estimate "안녕하세요"
📝 Token Estimate:
   Text length: 5 chars
   Estimated input tokens: ~1
   Estimated output tokens: ~1
   Estimated total: ~2
```

### 전체 요약
```bash
$ ./token_tracker_wrapper.sh

📊 OLLAMA CLOUD TOKEN USAGE SUMMARY
======================================================================

⏱️  Current Session:
   API Calls: 25
   Input Tokens: 45,230
   Output Tokens: 32,150
   Total Tokens: 77,380

📅 Today:
   API Calls: 45
   Total Tokens: 125,400

🔍 By Model:
   kimi-k2.5
      Calls:   120 | Tokens:   456,000
   qwen3-coder
      Calls:    89 | Tokens:   234,500
```

## 🔧 OpenClaw 통합

이 스킬은 OpenClaw와 통합하여 자동으로 토큰 사용량을 추적할 수 있습니다.

## 💾 데이터 저장

모든 사용량 데이터는 다음 위치에 저장됩니다:
```
~/.openclaw/data/ollama_token_usage.json
```

---

시스템이 준비되었습니다! 🎉
