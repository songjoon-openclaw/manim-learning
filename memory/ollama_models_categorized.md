# Ollama Cloud 모델 분류 및 성능 가이드

_생성일: 2026-03-18_
_총 모델 수: 9개_

---

## 📊 성능/인기도 순위 (2026년 기준)

| 순위 | 모델 | 별명 | Pulls | 주요 특징 |
|------|------|------|-------|-----------|
| 1 | **qwen3.5** | `qwen35` | 1.3M | 최신 멀티모달, 201개 언어 |
| 2 | **qwen3-coder:480b** | `qwen` | 3.6M | 코딩 전문, agentic |
| 3 | **nemotron-3-nano** | `nemotron` | 205.6K | 효율적 agentic, 30B |
| 4 | **kimi-k2.5** | `kimi` | 139.4K | 멀티모달 + agentic |
| 5 | **minimax-m2.5** | `minimax` | 113.5K | 생산성/코딩, 가성비 |
| 6 | **devstral-2** | `devstral` | 107.3K | 코드 에이전트, 123B |
| 7 | **glm-5** | `glm` | 95.1K | 강력한 추론, 744B |
| 8 | **deepseek-v3.2** | `deepseek` | 80.1M* | 추론, 기본 모델 |
| 9 | **qwen3-next:80b** | `qwen-next` | 369.8K | 범용, 80B |

*참고: deepseek-r1 (로컬) 기준, 클라우드 버전은 별도 집계

---

## 🎯 용도별 분류

### 💻 코딩/개발 (Coding)
| 모델 | 별명 | 추천도 | 이유 |
|------|------|--------|------|
| **qwen3-coder:480b** | `qwen` | ⭐⭐⭐⭐⭐ | 최고의 agentic 코딩 모델 |
| **devstral-2** | `devstral` | ⭐⭐⭐⭐⭐ | 코드베이스 탐색 및 에디팅 |
| **minimax-m2.5** | `minimax` | ⭐⭐⭐⭐ | 생산성 + 코딩 균형 |
| **qwen3.5** | `qwen35` | ⭐⭐⭐⭐ | 멀티모달 코딩 지원 |

**사용 예시:**
```bash
/model qwen        # 복잡한 코딩 작업
/model devstral    # 코드 리뷰 및 리팩토링
/model minimax     # 빠른 프로토타이핑
```

---

### 🧠 추론/수학 (Reasoning)
| 모델 | 별명 | 추천도 | 이유 |
|------|------|--------|------|
| **glm-5** | `glm` | ⭐⭐⭐⭐⭐ | 92.7% AIME, 77.8% SWE-bench |
| **deepseek-v3.2** | `deepseek` | ⭐⭐⭐⭐⭐ | 강력한 추론 능력 |
| **qwen3.5** | `qwen35` | ⭐⭐⭐⭐ | thinking 모드 지원 |
| **kimi-k2.5** | `kimi` | ⭐⭐⭐⭐ | instant + thinking 모드 |

**사용 예시:**
```bash
/model glm         # 수학적 증명, 복잡한 문제
/model deepseek    # 기본 추론 작업
/model qwen35      # 다단계 추론
```

---

### 🌐 멀티모달/비전 (Multimodal/Vision)
| 모델 | 별명 | 추천도 | 이유 |
|------|------|--------|------|
| **kimi-k2.5** | `kimi` | ⭐⭐⭐⭐⭐ | 네이티브 멀티모달 |
| **qwen3.5** | `qwen35` | ⭐⭐⭐⭐ | vision + text |
| **nemotron-3-nano** | `nemotron` | ⭐⭐⭐ | agentic + vision |

**사용 예시:**
```bash
/model kimi        # 이미지 분석 + 텍스트
/model qwen35      # 멀티모달 작업
```

---

### 🌍 다국어/한국어 (Multilingual)
| 모델 | 별명 | 추천도 | 이유 |
|------|------|--------|------|
| **qwen3.5** | `qwen35` | ⭐⭐⭐⭐⭐ | 201개 언어 지원 |
| **kimi-k2.5** | `kimi` | ⭐⭐⭐⭐ | 중국어/영어 강점 |
| **minimax-m2.5** | `minimax` | ⭐⭐⭐ | 다국어 지원 |

**사용 예시:**
```bash
/model qwen35      # 한국어 작업
/model kimi        # 중국어/영어 작업
```

---

### ⚡ 빠른 응답/경량 (Fast/Lightweight)
| 모델 | 별명 | 추천도 | 이유 |
|------|------|--------|------|
| **nemotron-3-nano** | `nemotron` | ⭐⭐⭐⭐⭐ | 30B, 효율적 |
| **minimax-m2.5** | `minimax` | ⭐⭐⭐⭐ | 빠른 응답 |
| **qwen3-next:80b** | `qwen-next` | ⭐⭐⭐ | 80B, 균형잡힘 |

**사용 예시:**
```bash
/model nemotron    # 빠른 간단한 작업
/model minimax     # 실시간 응답 필요시
```

---

### 🤖 Agentic/자동화 (Agentic)
| 모델 | 별명 | 추천도 | 이유 |
|------|------|--------|------|
| **qwen3-coder:480b** | `qwen` | ⭐⭐⭐⭐⭐ | 최고의 agentic 코딩 |
| **devstral-2** | `devstral` | ⭐⭐⭐⭐⭐ | SWE-bench 72.2% |
| **kimi-k2.5** | `kimi` | ⭐⭐⭐⭐ | agentic swarm 지원 |
| **nemotron-3-nano** | `nemotron` | ⭐⭐⭐⭐ | 효율적 agentic |

**사용 예시:**
```bash
/model qwen        # 복잡한 agentic 워크플로우
/model devstral    # 코드 에이전트
/model kimi        # 멀티모달 에이전트
```

---

## 🎛️ 서브에이전트 모델 선택 가이드

### 작업 유형별 추천

| 작업 유형 | 1순위 | 2순위 | 3순위 |
|-----------|-------|-------|-------|
| **코딩** | `qwen` | `devstral` | `minimax` |
| **수학/추론** | `glm` | `deepseek` | `qwen35` |
| **리서치** | `kimi` | `qwen35` | `deepseek` |
| **빠른 작업** | `nemotron` | `minimax` | `qwen-next` |
| **멀티모달** | `kimi` | `qwen35` | - |
| **한국어** | `qwen35` | `kimi` | `minimax` |
| **Agentic** | `qwen` | `devstral` | `kimi` |

---

## 💰 비용 효율성 팁

### Free Tier (동시 1개)
- **가성비 최고**: `minimax` (113.5K pulls, 생산성+코딩)
- **속도 우선**: `nemotron` (30B, 가벼움)
- **범용**: `qwen-next` (80B, 균형)

### Pro Tier ($20/월, 동시 3개)
- **조합 추천**: `qwen` (코딩) + `glm` (추론) + `kimi` (멀티모달)
- **밸런스**: `qwen35` (범용) + `devstral` (코딩) + `nemotron` (속도)

### Max Tier ($100/월, 동시 10개)
- **풀 스택**: 모든 모델 동시 사용 가능
- **용도별 전문화**: 코딩/추론/멀티모달 각각 최적 모델 선택

---

## 📋 빠른 참조 카드

```bash
# 코딩
/model qwen

# 추론
/model glm

# 멀티모달
/model kimi

# 빠른 작업
/model nemotron

# 한국어
/model qwen35

# 기본
/model deepseek
```

---

## 🔗 관련 문서

- [Ollama 공식 문서](https://ollama.com)
- [Ollama Cloud 모델 목록](https://ollama.com/search?c=cloud)
- [OpenClaw 설정 가이드](../AGENTS.md)

---

_마지막 업데이트: 2026-03-18_
