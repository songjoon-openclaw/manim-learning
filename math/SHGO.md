# SHGO 원리 설명 영상

## 기본 정보

| 항목 | 값 |
|------|-----|
| **제목** | SHGO: Simplicial Homology Global Optimization |
| **기간** | 42초 |
| **해상도** | 480p15 |
| **파일 크기** | 705KB |
| **제작 도구** | Manim Community v0.20.1 |
| **생성일** | 2026-03-14 06:20 UTC |

## 콘텐츠 구성

### 씬 1: 개요
- SHGO 개념 소개
- 심플렉스 복합체를 이용한 위상 기반 전역 최적화

### 씬 2: 샘플링 및 심플렉스 구성
- 2D 좌표계에서 점 샘플링
- 삼각형 심플렉스 3개 시각화
- 공간 형태 근사 설명

### 씬 3: 호몰로지 직관
- 함수 지형의 "서로 다른 분지" 위상적 구분
- 호몰로지 그룹 변화(hgr)와 유망 영역 개수의 대응
- 3개의 유망 분지를 원형으로 표현

### 씬 4: 지역 최적화 후보 식별
- 1D 함수 그래프 (다중 지역 최소)
- 3개의 지역 최소 후보점 표시 (빨강)
- 전역 탐색으로 고른 후보에만 지역 최적화 집중

### 씬 5: 전역성 보장 및 수렴
**핵심 포인트:**
1. 심플리셜 샘플링: 공간 커버를 구조적으로 확장
2. 위상 신호(hgr): 새로운 분지 발견 여부를 추적
3. 지역 최적화 결합: 후보마다 정밀 수렴
4. 기본 simplicial 샘플링은 조건부 이론 보장(특히 매끄러운 경우)을 제공

### 씬 6: 요약
1. 샘플링으로 심플렉스 복합체를 만든다
2. 호몰로지 정보를 이용해 유망 분지를 찾는다
3. 분지별 지역 최적화로 전역 최소를 갱신한다
4. 핵심: **위상 + 지역해석의 결합으로 전역 탐색 효율을 높인다**

## 기술 특징

### 시각화
- 배경색: 어두운 남색 (#0D1220)
- 텍스트 폰트: NanumGothic
- 색상: BLUE_C(제목), YELLOW(그래프), TEAL(심플렉스), GREEN(분지), RED(후보점)

### 정확성 검증
Gemini 2차 검증 수행 (Endres 논문 & SciPy 문서 기준):
- ✅ CORRECT: 샘플링으로 심플렉스 구성
- ✅ CORRECT: 유망 후보만 지역 최적화
- ⚠️ CAUTION: hgr 변화와 분지 대응 (위상학적 특징으로 재표현)
- ⚠️ CAUTION: 이론 수렴 보장 (조건부로 표기)

### 애니메이션
- 총 29개 프레임
- 각 씬마다 충분한 대기 시간 (1.2~2.8초)
- FadeIn/Out, Write, Create, LaggedStart 애니메이션

## 파일 위치

**로컬:**
```
/home/node/.openclaw/workspace/shgo_explainer.py  (스크립트)
/home/node/.openclaw/workspace/media/videos/shgo_explainer/480p15/SHGOExplainerKorean.mp4  (출력)
```

**Discord:**
- Channel: `#일반` (1281964529940435047)
- Message: 1482273384154005597 (영상 첨부)

**Git:**
- Commit: `55e20c2` — 🎨 SHGO 원리 설명 Manim 영상 스크립트 추가

## 재렌더링 방법

고해상도(1080p60)로 재렌더하고 싶다면:

```bash
cd /home/node/.openclaw/workspace
export PATH="$HOME/.local/bin:$PATH"
uv run --with manim manim shgo_explainer.py SHGOExplainerKorean -p --media_dir media
# -p: 1080p60 (프리뷰)
# -qh: 1440p60 (고화질)
```

## 사용처

- 대학원 세미나/발표 자료
- 전역 최적화 교육 영상
- SHGO 알고리즘 설명 보충 자료
