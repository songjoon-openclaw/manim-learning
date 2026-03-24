# Web Searcher 🔍

OpenClaw 환경에서 웹 검색을 수행하는 서브에이전트 스킬

## 기능

| 기능 | 설명 |
|------|------|
| 🔗 Gemini Provider | Google Search + AI 기반 검색 |
| ⚡ 병렬 처리 | 다중 검색어 동시 실행 |
| 📝 결과 정제 | 중복 제거 및 요약 제공 |
| 🔄 Provider 비교 | Tavily vs Gemini 비교 |

## 설치

```bash
# 스킬 디렉토리 이동
cd skills/web-searcher

# 필요시 Tavily 사용을 위한 패키지 설치
pip install -r requirements.txt
```

## 사용법

### 1. Python API

```python
from skills.web_searcher.searcher import WebSearcher, search_web

# 기본 검색
searcher = WebSearcher()
results = searcher.search("Python asyncio")

# 결과 요약
summary = searcher.summarize_results(results)
print(summary)

# 병렬 검색
results = searcher.search_parallel([
    "FastAPI",
    "Pydantic",
    "SQLAlchemy"
])
```

### 2. CLI

```bash
# 단일 검색
python scripts/search.py "AI 트렌드"

# 다중 검색
python scripts/search.py "Python" "FastAPI" "Docker"

# 결과 수 제한
python scripts/search.py "머신러닝" --limit 3

# JSON 출력
python scripts/search.py "검색어" --json

# Tavily vs Gemini 비교
python scripts/search.py "AI 트렌드" --compare
```

### 3. OpenClaw 워크플로우

```python
# 웹 검색 서브에이전트 스폰
results = sessions_spawn(
    task="웹 검색: Python 3.12 새 기능",
    model="kimi"
)
```

## 파일 구조

```
web-searcher/
├── SKILL.md                    # 스킬 정의
├── searcher.py                 # 핵심 검색 클래스
├── requirements.txt            # 의존성
├── README.md                   # 이 파일
├── scripts/
│   └── search.py               # CLI 스크립트
└── references/
    └── provider_comparison.md  # Tavily vs Gemini 비교
```

## Provider 비교

| 항목 | Gemini | Tavily |
|------|--------|--------|
| 가격 | 무료 (Free Tier) | 무료 + 유료 |
| 요약 품질 | 좋음 | 우수 |
| 응답 속도 | 매우 빠름 | 빠름 |
| 한국어 | 우수 | 좋음 |
| 설정 | GCP 필요 | API 키 필요 |

## 환경 변수

```bash
# Tavily 사용 시
export TAVILY_API_KEY="tvly-your-key"

# Gemini는 OpenClaw 환경에서 자동 설정됨
```

## 예시 출력

```markdown
**총 5개 결과**

1. **Python 공식 문서** (<https://docs.python.org>)
   Python 프로그래밍 언어 공식 문서...

2. **FastAPI** (<https://fastapi.tiangolo.com>)
   고성능 Python 웹 프레임워크...
```

## 라이선스

MIT License
