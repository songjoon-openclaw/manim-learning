# ERRORS.md - 에러 기록

## 에러 항목

### [날짜/시간] - 에러 요약
- **상황**: 
- **에러 메시지**: 
- **원인**: 
- **해결 방법**: 
- **예방 조치**: 

---

## 과거 에러


### 2026-03-24 16:21 UTC - Gemini API Quota Exhausted (재발)
- **상황**: Heartbeat #2 iteration에서 OpenClaw updates 검색 시도
- **에러 메시지**: 429 RESOURCE_EXHAUSTED, gemini-2.5-flash 20req/day limit
- **원인**: 일일 quota 초과 (16:11 UTC에도 발생 기록)
- **해결 방법**: Tavily Search API (tvly-dev-...) 사용 검토, 또는 Batch API/Flash-Lite 모델
- **예방 조치**: TOOLS.md의 Fallback 전략을 실제로 구현해야 함
