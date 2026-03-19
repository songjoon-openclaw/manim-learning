# Ollama Cloud Real-time Token Tracker Guide

## 🎉 완성!

실시간 Ollama Cloud 토큰 사용량 추적 스킬이 준비되었습니다!

## 📁 생성된 파일

| 파일 | 설명 |
|------|------|
| `realtime_tracker.py` | 메인 Python 스크립트 |
| `realtime_tracker_wrapper.sh` | 실행 래퍼 |
| `SKILL.md` | 사용 가이드 |

## 🚀 사용 방법

### 기본 사용
```bash
cd /home/node/.openclaw/workspace/tools/ollama_usage
./realtime_tracker_wrapper.sh
```

### 고급 명령어

```bash
# 티어 선택 (free/pro/max)
./realtime_tracker_wrapper.sh --tier pro

# 고갈 예상 시간
./realtime_tracker_wrapper.sh --estimate

# 알림 확인
./realtime_tracker_wrapper.sh --alert

# 수동 로깅
./realtime_tracker_wrapper.sh --log "ollama-cloud/kimi-k2.5" 5000

# JSON 출력
./realtime_tracker_wrapper.sh --json
```

## 📊 기능

### ✅ 실시간 추적
- 일일 사용량 (Daily)
- 주간 사용량 (Weekly)
- 모델별 분석
- 진행률 바

### ⚠️ 알림 시스템
| 상태 | 임계값 | 조치 |
|------|--------|------|
| 🟢 NORMAL | < 50% | 정상 사용 |
| 🟡 MODERATE | 50-75% | 모니터링 |
| 🟠 HIGH | 75-90% | 절약 모드 |
| 🔴 CRITICAL | > 90% | 경량 모델 전환 |

### 💡 절약 전략

**HIGH 상태일 때:**
```bash
# 경량 모델로 전환
/model nemotron
```

**CRITICAL 상태일 때:**
```bash
# 즉시 전환
/model nemotron
# 짧은 응답만
```

## 📈 모델별 토큰 소모

| 모델 | 1회당 토큰 | 효율성 |
|------|-----------|--------|
| nemotron-3-nano | 1,500 | ⭐⭐⭐⭐⭐ |
| minimax-m2.5 | 3,000 | ⭐⭐⭐⭐ |
| devstral-2 | 4,500 | ⭐⭐⭐ |
| qwen3.5 | 6,000 | ⭐⭐⭐ |
| kimi-k2.5 | 7,500 | ⭐⭐ |
| deepseek-v3.2 | 9,000 | ⭐⭐ |
| glm-5 | 10,500 | ⭐ |
| qwen3-coder:480b | 12,000 | ⭐ |

## 💾 데이터 저장

```
~/.openclaw/data/ollama_realtime_usage.json
```

## 🔧 OpenClaw 통합

자동 로깅을 위해 `AGENTS.md`에 추가:
```python
# After each model call
from ollama_usage.realtime_tracker import OllamaUsageTracker
tracker = OllamaUsageTracker()
tracker.log_request(model, input_tokens, output_tokens)
```

---

시스템이 준비되었습니다! 🎉
