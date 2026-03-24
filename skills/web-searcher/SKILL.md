---
name: web-searcher
description: |
  OpenClaw 환경에서 웹 검색을 수행하는 서브에이전트 스킬.
  web_search 도구(Gemini provider)를 사용하여 검색어를 병렬로 처리하고, 
  결과를 정제/요약하여 제공함.
  
  사용 시기:
  - 사용자가 웹 검색 서브에이전트를 생성하려 할 때
  - 다중 검색어 병렬 처리가 필요할 때
  - Tavily vs Gemini 검색 비교가 필요할 때
  - 검색 결과 정제/요약 로직이 필요할 때
---

# Web Searcher Skill

## 개요

OpenClaw의 `web_search` 도구를 활용한 웹 검색 서브에이전트.
Gemini provider 기반으로 검색 결과를 제공하며, 다중 검색어 병렬 처리와 
결과 정제/요약 기능을 포함함.

## 주요 기능

1. **web_search 도구 사용 (Gemini provider)**
   - Google Search 기반 웹 검색
   - 한국어/영어 모두 지원
   - 최신 정보 수집 가능

2. **검색 결과 정제 및 요약**
   - 중복 제거 및 관련성 필터링
   - Markdown 형태로 정제된 결과 반환
   - 출처 URL 포함

3. **다중 검색어 병렬 처리**
   - 여러 검색어 동시 실행
   - 결과 통합 및 중복 제거
   - 최대 10개 검색어 동시 처리

4. **Tavily vs Gemini 검색 비교**
   - Tavily: 고급 요약, 정확성 우수, API 키 필요
   - Gemini: 무료, 빠른 응답, 간결한 결과

## 사용법

### 기본 검색

```python
from skills.web_searcher.searcher import WebSearcher

searcher = WebSearcher()
results = searcher.search("최신 AI 뉴스")
print(results)
```

### 다중 검색어 병렬 처리

```python
queries = [
    "Python asyncio 사용법",
    "FastAPI 튜토리얼",
    "Docker 컨테이너화"
]
results = searcher.search_parallel(queries)
```

### 결과 정제 및 요약

```python
raw_results = searcher.search_raw("머신러닝 트렌드")
summary = searcher.summarize_results(raw_results, max_results=5)
```

## 스크립트 실행

```bash
# 단일 검색
python skills/web_searcher/scripts/search.py "검색어"

# 다중 검색어
python skills/web_searcher/scripts/search.py "검색어1" "검색어2" "검색어3"

# 결과 개수 지정
python skills/web_searcher/scripts/search.py "검색어" --limit 5
```

## 참고 자료

- `scripts/search.py`: 실행 스크립트
- `searcher.py`: 검색 클래스 구현
- `references/provider_comparison.md`: Tavily vs Gemini 상세 비교

## 제한사항

- Gemini provider 사용 시 Google Cloud 프로젝트 필요
- 일일 검색 한도 존재 (Free Tier 기준)
- Tavily 사용 시 별도 API 키 필요 (`.env` 파일에 `TAVILY_API_KEY` 설정)
