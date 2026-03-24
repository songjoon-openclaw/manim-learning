# Tavily vs Gemini 검색 비교

## 개요

OpenClaw에서 사용 가능한 두 가지 웹 검색 제공자 비교

| 특성 | Gemini (Google Search) | Tavily Search |
|------|------------------------|---------------|
| **기반** | Google Search + Gemini AI | 전용 AI 검색 엔진 |
| **요약 품질** | ⭐⭐⭐ 좋음 | ⭐⭐⭐⭐⭐ 우수 |
| **응답 속도** | ⭐⭐⭐⭐⭐ 빠름 | ⭐⭐⭐⭐ 빠름 |
| **가격** | ⭐⭐⭐⭐⭐ 무료 (Free Tier) | ⭐⭐⭐⭐ 무료 + 유료 |
| **정확성** | ⭐⭐⭐⭐ 높음 | ⭐⭐⭐⭐⭐ 매우 높음 |

---

## Gemini Provider

### 장점

- **무료 사용**: Google Cloud Free Tier로 무료 이용 가능
- **빠른 응답**: Google 인프라 기반으로 빠른 처리
- **한국어 지원**: 한국어 검색 결과 우수
- **최신 정보**: 실시간 Google 검색 결과 활용
- **통합**: 다른 Gemini 기능과 연계 가능

### 단점

- **간결한 결과**: Tavily보다 상세한 요약이 부족할 수 있음
- **할당량 제한**: 일일/월간 API 호출 한도 존재
- **설정 필요**: Google Cloud 프로젝트 및 인증 설정

### 사용 시기

- 일반적인 정보 검색
- 빠른 결과 필요시
- 비용 효율적인 솔루션 필요시
- 한국어 콘텐츠 검색

---

## Tavily Provider

### 장점

- **고급 요약**: AI 기반 상세 요약 제공
- **관련성 필터링**: RAG(검색 증강 생성) 최적화
- **구조화된 출력**: JSON 형태로 정리된 결과
- **정확한 인용**: 출처 정보 명확

### 단점

- **API 키 필요**: 별도 API 키 발급 필요
- **유료 플랜**: 고급 기능은 유료
- **속도**: Gemini보다 약간 느림

### 사용 시기

- 리서치 및 학술 작업
- RAG 애플리케이션 구축
- 상세한 출처 정보 필요시
- 고품질 요약이 중요시

---

## 설정 방법

### Gemini 설정

```bash
# 환경 변수 설정
export GOOGLE_GENAI_USE_VERTEXAI=true
export GOOGLE_CLOUD_PROJECT=your-project-id
export GOOGLE_CLOUD_LOCATION=us-central1

# gcloud 인증
/home/node/google-cloud-sdk/bin/gcloud auth application-default login
```

### Tavily 설정

```bash
# .env 파일
TAVILY_API_KEY=tvly-your-api-key
```

---

## 성능 비교 예시

### 검색: "2024 AI 트렌드"

**Gemini 결과:**
```
1. **AI Trends 2024** (<...>)
   주요 트렌드: 멀티모달 AI, 에이전트 AI, 온디바이스 AI...
```

**Tavily 결과:**
```
{
  "results": [
    {
      "title": "AI Trends 2024",
      "url": "...",
      "content": "상세 요약 내용...",
      "score": 0.92,
      "raw_content": "원본 내용..."
    }
  ]
}
```

---

## 권장사항

| 사용 사례 | 추천 제공자 | 이유 |
|-----------|-------------|------|
| 일반 검색 | Gemini | 무료, 빠름 |
| 리서치 | Tavily | 고품질 요약 |
| RAG 시스템 | Tavily | 구조화된 출력 |
| 한국어 콘텐츠 | Gemini | 한국어 검색 우수 |
| 실시간 뉴스 | Gemini | 최신 정보 수집 |
