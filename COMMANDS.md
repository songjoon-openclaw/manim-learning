# 구조화된 명령어 (Phase 2) 🎯

빠르고 명확한 지시를 위한 표준 명령어들냥.

---

## 📋 명령어 형식

### 기본 구조
```
CMD_[작업]_[옵션]

예시:
- CMD_EXEC_KOREAN_NAME_TDD → 한글 이름 TDD 실행
- CMD_EXPLAIN_SHGO_QUICK → SHGO 한 줄 설명
- CMD_PLAN_ONLY → 계획만 보기 (결정은 주인님이)
```

---

## 🚀 기본 명령어

### CMD_EXEC (자동 실행 - 설명 없음)
```
형식: CMD_EXEC_[task-name]

동작:
- 이전에 계획한 작업을 그냥 실행
- 중간 보고만 함 (최종 결과만)
- 응답: "✅ 완료. 링크: [결과]"

예시:
주인님: "CMD_EXEC_EMAIL_TDD"
나: "✅ 이메일 검증 완료. [코드](링크) [테스트](링크)"
```

---

### CMD_PLAN_ONLY (계획만 보기)
```
형식: CMD_PLAN_ONLY

동작:
- 다음 작업의 계획만 제시
- "진행할까?" 물어보지 않음
- 주인님이 수정/승인 후 CMD_EXEC

예시:
주인님: "CMD_PLAN_ONLY"
나: "다음: URL 검증
  1. 형식 검증
  2. 도메인 존재 확인
  3. TDD로 구현
→ 주인님 승인 후 CMD_EXEC"
```

---

### CMD_QUICK_[topic] (한 줄 설명)
```
형식: CMD_QUICK_[주제]

동작:
- 주제를 한 줄로만 설명
- 자세한 건 FAQ.md 링크

예시:
주인님: "CMD_QUICK_SHGO"
나: "SHGO = 심플렉스로 골짜기 찾아 지역최적화. [상세](FAQ.md#SHGO)"

사용 가능한 주제:
- SHGO / TDD / HOMOLOGY / GEMINI / TOKEN
```

---

### CMD_EXPLAIN_[topic]_DETAILED (상세 설명)
```
형식: CMD_EXPLAIN_[주제]_DETAILED

동작:
- Gemini에게 상세 설명 생성 위임
- 내가 읽지 않고 직접 전달
- 자세한 이해가 필요할 때만

예시:
주인님: "CMD_EXPLAIN_HOMOLOGY_DETAILED"
나: "Gemini에게 설명 요청중..."
[Gemini 응답: 호몰로지 상세 설명]
```

---

### CMD_FAQ (FAQ 링크만)
```
형식: CMD_FAQ [검색어]

동작:
- FAQ.md에서 해당 내용 검색
- 링크만 제공

예시:
주인님: "CMD_FAQ SHGO"
나: "[SHGO가 뭐냐?](FAQ.md#SHGO가-뭐냐)"
```

---

### CMD_STATUS (현재 상태)
```
형식: CMD_STATUS

동작:
- 지금까지의 완료 사항
- 다음 할 일
- 토큰 사용량 요약

예시:
나: "✅ 완료: 한글 이름, 이메일, SHGO 영상
📅 다음: URL 검증
💾 이번 세션: 8.2K 토큰 (40원)"
```

---

### CMD_SUGGEST_NEXT (다음 작업 추천)
```
형식: CMD_SUGGEST_NEXT

동작:
- 다음에 할 만한 작업 추천
- 우선순위 표시

예시:
나: "다음 우선순위:
1️⃣ URL 검증 (난이도: 쉬움)
2️⃣ 신용카드 검증 (난이도: 중간)
3️⃣ JSON 파서 (난이도: 어려움)"
```

---

## 🎨 작업별 특화 명령어

### TDD 작업
```
CMD_TDD_[작업명]

예시:
- CMD_TDD_URL_VALIDATION
- CMD_TDD_CREDIT_CARD
- CMD_TDD_JSON_PARSER

동작:
1. Gemini가 test + implementation 생성
2. 자동 테스트 실행
3. Git push
4. "✅ 완료" 보고
```

---

### 영상 제작
```
CMD_MANIM_[주제]

예시:
- CMD_MANIM_TOPOLOGY
- CMD_MANIM_OPTIMIZATION
- CMD_MANIM_LINEAR_ALGEBRA

동작:
1. Gemini가 Manim 스크립트 생성
2. 렌더링 (480p)
3. Discord 업로드
4. "✅ 완료"
```

---

### 토큰 관련
```
CMD_TOKEN_[작업]

사용 가능:
- CMD_TOKEN_STATUS → 현재 토큰 사용량
- CMD_TOKEN_ESTIMATE → 작업별 예상 토큰
- CMD_TOKEN_OPTIMIZE → 최적화 제안
```

---

## 🔄 복합 명령어

### CMD_FULL_PIPELINE (처음부터 끝까지)
```
형식: CMD_FULL_PIPELINE [task-description]

동작:
1. 주인님 설명 → 나가 계획 수립
2. 주인님 승인 → Gemini가 코드/스크립트 생성
3. 자동 테스트 실행
4. Git push
5. 최종 보고

예시:
주인님: "CMD_FULL_PIPELINE 전화번호 검증"
나: "[자동 진행...] ✅ 완료. [코드](링크)"
```

---

### CMD_ITERATE_UNTIL_PERFECT (반복 개선)
```
형식: CMD_ITERATE_UNTIL_PERFECT [task]

동작:
1. Gemini 생성
2. Gemini 검증
3. 문제 발견하면 자동 개선
4. 최대 3회 반복
5. 완료

예시:
주인님: "CMD_ITERATE_UNTIL_PERFECT 이메일 검증"
→ [자동으로 반복 개선, 최종 테스트 통과]
```

---

## 📊 조회 명령어

### CMD_LIST_VALIDATORS
```
생성된 모든 validator 목록 보기
```

---

### CMD_LIST_SCRIPTS
```
생성된 모든 자동화 스크립트 목록 보기
```

---

### CMD_GIT_LOG
```
최근 10개 Git commit 보기
```

---

## 🎯 사용 가이드

### 명령어 없을 때 (기본)
```
주인님: "다음 할 일이 뭐야?"
나: "✅ Phase 1 완료. 다음: [계획](NEXT_PLAN.md) 진행냥?"
```

### 명령어 있을 때 (빠름)
```
주인님: "CMD_PLAN_ONLY"
나: "[계획만 표시]"

주인님: "CMD_EXEC_NEXT"
나: "[자동 실행, 링크만]"
```

---

## 📋 명령어 치트시트

```
자동 실행:      CMD_EXEC_[task]
계획만:         CMD_PLAN_ONLY
한 줄 설명:     CMD_QUICK_[topic]
상세 설명:      CMD_EXPLAIN_[topic]_DETAILED
FAQ:            CMD_FAQ [검색어]
상태:           CMD_STATUS
다음 추천:      CMD_SUGGEST_NEXT
TDD:            CMD_TDD_[task]
영상:           CMD_MANIM_[topic]
토큰:           CMD_TOKEN_[작업]
처음부터 끝:    CMD_FULL_PIPELINE [description]
반복 개선:      CMD_ITERATE_UNTIL_PERFECT [task]
```

---

**명령어로 토큰 절약하자냥!** 🚀
