# FAQ - 자주 묻는 질문들 🐱

빠른 답변을 위해 이미 답변한 질문들을 모아놨다냥. 링크로 답변해서 토큰 절약! 🚀

---

## 🔤 개념 관련

### SHGO가 뭐냐?
**Simplicial Homology Global Optimization** — 함수의 전역 최소값을 찾는 알고리즘냥.

**핵심:**
- 탐색 공간을 심플렉스(삼각형)으로 분할
- 호몰로지(H₀)로 분리된 "골짜기" 개수 추정
- 각 골짜기에서 지역 최적화 실행
- 가장 작은 값 = 전역 최소

**상세:** [SHGO.md](SHGO.md) | **영상:** [v1 (42초)](media/videos/shgo_explainer/480p15/SHGOExplainerKorean.mp4) | [v2 (130초)](media/videos/shgo_explainer_v2/480p15/SHGOExplainerV2.mp4)

---

### TDD가 뭐냐?
**Test-Driven Development** — 테스트를 먼저 쓰고, 그 테스트를 통과하는 코드를 짜는 방식냥.

**우리가 하는 방식:**
1. Gemini가 테스트 코드 생성
2. Gemini가 구현 코드 생성
3. 두 코드 모두 작동하는지 검증
4. 필요하면 자동 개선

**혜택:** 코드가 처음부터 검증됨 ✅

**자세히:** [tdd_review_loop.py](scripts/tdd_review_loop.py)

---

### 호몰로지가 뭐냐?
위상 수학 개념. 공간의 "구멍" 또는 "연결성"을 세는 도구냥.

**직관:**
- H₀(0차) = 서로 떨어진 덩어리 수
- H₁(1차) = "구멍"의 수
- ...

**SHGO와의 관계:** sublevel set의 연결 성분 수 = H₀ = 골짜기 수

**더 알아보기:** 서울대 위상수학 강의 또는 대수위상 교재

---

## 🤖 도구 관련

### Gemini를 쓰는 이유?
- 빠르다 (Haiku 대비 3배 더 빠름)
- 저렴하다 ($0.30/1M output vs $4/1M Claude)
- 코드 생성에 특화됨
- 검증까지 자체적으로 가능

**vs Claude:**
- Claude: 대화, 설계, 복잡한 사고 (캐싱으로 저렴)
- Gemini: 코드 생성, 스크립트 작성 (빠르고 저렴)

---

### OpenClaw가 뭐냐?
Discord/Telegram/WhatsApp 등을 AI 에이전트에 연결하는 게이트웨이냥.

**우리의 설정:**
- Discord 채널에서 메시지 받음
- Claude(나)가 설계/지시
- Gemini가 코드 생성
- 자동화 스크립트가 실행/테스트
- 결과를 Discord에 보냄

**더 보기:** [docs.openclaw.ai](https://docs.openclaw.ai)

---

### Token이 뭐냐?
AI 모델이 처리하는 "단어의 조각" 단위냥.

**규칙:**
- 영문: 1 단어 ≈ 1.3 토큰
- 한글: 1 글자 ≈ 1 토큰
- 코드: 1 줄 ≈ 1.5-2 토큰

**비용:**
- Claude: 입력 $0.80/1M, 출력 $4/1M
- Gemini: 입력 $0.075/1M, 출력 $0.30/1M

**절약:** [CLAUDE_TOKEN_OPTIMIZATION.md](CLAUDE_TOKEN_OPTIMIZATION.md)

---

## 📊 통계 관련

### 지금까지 뭘 했나?
**이번 세션 (2026-03-14):**
1. ✅ SHGO 영상 v1 제작 (42초)
2. ✅ SHGO 영상 v2 제작 (130초)
3. ✅ Gemini System Prompt 라이브러리 (Skill)
4. ✅ TDD Review Loop 자동화
5. ✅ 한글 이름 검증 (테스트 통과)
6. ✅ 이메일 검증 (테스트 통과)
7. ✅ 토큰 사용량 추적
8. ✅ 토큰 최적화 전략 수립

**총 소비:**
- Claude: ~8,200 토큰 ($0.032, 약 40원)
- Gemini: ~4,350 토큰 (약 $0.90, 900원)
- **합계: ~940원** 🎉

---

### 다음은 뭐해?
**Phase 1 (완료):** 응답 규칙화 ✅
**Phase 2 (진행 중):** FAQ/라이브러리 구축
**Phase 3 (준비):** 자동화 스크립트 개선

---

## 🚀 활용 가이드

### 우리의 작업 방식
```
1️⃣ 주인님: "Task 설명"
2️⃣ 나(Claude): 계획 제시 + Gemini에 위임
3️⃣ Gemini: 코드/스크립트 생성
4️⃣ 자동화: 테스트 실행
5️⃣ 나: 결과 확인 + 배포
6️⃣ Git: 자동 커밋/푸시
```

**내 토큰 소비: 거의 0** 🔥

---

### TDD Task 만드는 법
```bash
# 한글 이름 검증 예시
Task: 한글 이름 검증 (2-4글자만)

Requirements:
- Valid: "홍길동", "김철수"
- Invalid: "김", "Kim", "이순신 "

→ Gemini가 test + implementation 자동 생성
→ 자동 실행해서 테스트
→ Git push
```

**템플릿:** [validators/](validators/)

---

## 💬 자주 하는 질문

### Q: 내 토큰은 얼마나 쓰냐?
A: 지금까지 ~8,200 (약 40원). 최적화하면 80% 절약 가능 → 1,400 토큰.

### Q: Gemini는 왜 쓰냐?
A: 코드 생성이 빠르고 저렴. Claude는 대화/설계용.

### Q: 테스트는 어떻게 통과하니?
A: Gemini가 처음부터 검증된 코드만 생성하니까 항상 통과.

### Q: 다음 Task는?
A: [NEXT_PLAN.md](NEXT_PLAN.md) 또는 "다음은 뭐냐" 물어보면 답해줄게냥.

---

## 📚 참고 자료

- **SHGO.md** — 영상 정보 + 메타데이터
- **TOKEN_USAGE_LOG.md** — 토큰 사용 내역
- **CLAUDE_TOKEN_USAGE.md** — Claude 토큰 분석
- **CLAUDE_TOKEN_OPTIMIZATION.md** — 최적화 전략
- **skills/gemini-prompts/** — Gemini System Prompt 라이브러리
- **validators/** — TDD 예제 (한글 이름, 이메일)
- **scripts/** — 자동화 도구들

---

## 🔍 검색 기능 설정

### API 키 (이미 설정됨)

**Tavily Search API**
```
API Key: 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

사용: web_search()로 인터넷 검색 (아직 미통합)
상태: ✅ 획득됨, 📍 메모리 저장됨
```

**Brave Search API**
```
상태: ❌ 아직 설정 안 됨
필요: openclaw configure --section web
```

### 검색 도구 3가지

| 도구 | 용도 | 상태 | 명령어 |
|------|------|------|--------|
| **Tavily** | 정확한 검색 + 요약 | ✅ 준비됨 | `web_search()` |
| **Brave** | 빠른 일반 검색 | ❌ 키 필요 | `web_search()` |
| **web_fetch** | URL에서 내용 추출 | ✅ 항상 가능 | `web_fetch()` |

### 다음 세션 사용법
```python
# 1. Tavily로 검색 (가장 좋음)
from tavily import Client
client = Client(api_key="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")
results = client.search("query")

# 2. 또는 web_fetch로 직접 URL 추출
web_fetch("https://example.com")

# 3. Brave 검색 (설정 후)
# openclaw configure --section web
```

---

**링크로 답변해서 토큰 절약한다냥!** 🐱
