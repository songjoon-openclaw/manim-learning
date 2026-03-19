# Ollama 종합 조사 리포트 (2026-03-18)

> 작성: 서브에이전트 리서치 | 날짜: 2026-03-18 | 출처: ollama.com, docs.ollama.com

---

## 목차

1. [Ollama란?](#1-ollama란)
2. [2026년 인기 모델 목록](#2-2026년-인기-모델-목록)
3. [Ollama Cloud vs 로컬 설치](#3-ollama-cloud-vs-로컬-설치)
4. [모델 추천 Top 10 (OpenClaw 통합 기준)](#4-모델-추천-top-10-openclaw-통합-기준)
5. [사용법 및 베스트 프랙티스](#5-사용법-및-베스트-프랙티스)
6. [OpenClaw와의 통합](#6-openclaw와의-통합)
7. [요약 및 권장사항](#7-요약-및-권장사항)

---

## 1. Ollama란?

Ollama는 오픈소스 LLM을 로컬 또는 클라우드에서 손쉽게 실행할 수 있는 런타임 플랫폼이다. llama.cpp 기반으로 동작하며, macOS / Linux / Windows를 지원한다.

### 핵심 특징
- **OpenAI 호환 REST API**: `http://localhost:11434/api`
- **Python/JS 라이브러리 공식 지원**: `pip install ollama`, `npm i ollama`
- **Docker 공식 이미지**: `ollama/ollama`
- **Cloud 모드**: 로컬 모델 없이 클라우드 모델을 동일 API로 사용
- **OpenClaw 공식 통합**: `ollama launch openclaw` 명령으로 바로 연동

### 설치
```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows (PowerShell)
irm https://ollama.com/install.ps1 | iex
```

---

## 2. 2026년 인기 모델 목록

### 📊 전체 인기 모델 현황 (다운로드 기준)

| 순위 | 모델명 | 파라미터 | 태그 | 다운로드 수 |
|------|--------|----------|------|------------|
| 1 | **llama3.1** | 8B, 70B, 405B | tools | 111.4M |
| 2 | **qwen2.5** | 0.5B~72B | tools | 24.5M |
| 3 | **qwen3** | 0.6B~235B | tools, thinking | 24.3M |
| 4 | **deepseek-r1** | 1.5B~671B | tools, thinking | 80.1M |
| 5 | **llama3.2** | 1B, 3B | tools | 61.1M |
| 6 | **gemma3** | 270M~27B | vision, cloud | 33.6M |
| 7 | **mistral** | 7B | tools | 26.6M |
| 8 | **llama3.3** | 70B | tools | 3.4M |
| 9 | **phi4** | 14B | - | 7.3M |
| 10 | **deepseek-v3** | 671B | - | 3.7M |

---

### 🖥️ 코딩 전문 모델

| 모델명 | 파라미터 | 특징 | 추천 용도 |
|--------|----------|------|---------|
| **qwen2.5-coder** | 0.5B~32B | tools 지원, 코드 추론 강화 | 코드 생성, 리뷰, 버그 수정 |
| **qwen3-coder** | 30B, 480B | tools, cloud, 에이전트 최적화 | 에이전트 코딩 워크플로우 |
| **qwen3-coder-next** | cloud | 로컬 개발 최적화 | 빠른 코딩 어시스턴트 |
| **deepseek-coder** | 1.3B~33B | 2조 토큰 학습 | 코드 완성, 설명 |
| **deepseek-r1** | 8B~671B | 추론+코딩 강화 | 복잡한 알고리즘 문제 |
| **starcoder2** | 3B~15B | 투명하게 학습된 오픈 코드 LLM | 다양한 언어 지원 |
| **codegemma** | 2B, 7B | FIM(fill-in-middle) 지원 | 코드 자동 완성 |
| **devstral-small-2** | 24B | vision+tools, 코드베이스 탐색 | SW 엔지니어링 에이전트 |
| **devstral-2** | 123B | cloud, 멀티파일 편집 | 대규모 코드베이스 작업 |

---

### 💬 일반 작업 모델

| 모델명 | 파라미터 | 특징 | 추천 용도 |
|--------|----------|------|---------|
| **llama3.1** | 8B, 70B | tools, 범용성 | 대화, 요약, 번역 |
| **llama3.3** | 70B | tools, 405B급 성능 | 고성능 일반 작업 |
| **qwen3** | 4B~235B | tools+thinking, 100+언어 | 다국어, 추론, 에이전트 |
| **qwen3.5** | 0.8B~122B | vision+tools+thinking, cloud | 멀티모달 일반 작업 |
| **mistral** | 7B | tools | 가벼운 범용 모델 |
| **mistral-nemo** | 12B | tools, 128k 컨텍스트 | 긴 문서 처리 |
| **mistral-small** | 22B, 24B | tools | 중형 범용 모델 |
| **gemma3** | 1B~27B | vision, 단일 GPU | Google 공식 모델 |
| **phi4** | 14B | Microsoft, 고성능 소형 | 효율적인 추론 |
| **deepseek-r1** | 1.5B~671B | thinking 모드 | 수학, 논리 추론 |

---

### 👁️ 비전(멀티모달) 모델

| 모델명 | 파라미터 | 특징 |
|--------|----------|------|
| **llama3.2-vision** | 11B, 90B | 이미지 추론, instruction-tuned |
| **gemma3** | 1B~27B | 비전+언어, 단일 GPU에서 실행 |
| **llava** | 7B, 13B, 34B | 범용 멀티모달, 비전+대화 |
| **minicpm-v** | 8B | 비전-언어 이해 특화 |
| **qwen3.5** | 0.8B~122B | 멀티모달, cloud 지원 |
| **qwen3-vl** | 2B~235B | 비전+tools+thinking, 강력한 VL 모델 |
| **devstral-small-2** | 24B | 비전+tools, 코드베이스 비주얼 이해 |

---

### 🧮 임베딩 모델

| 모델명 | 파라미터 | 특징 |
|--------|----------|------|
| **nomic-embed-text** | - | 대형 컨텍스트 창, 인기 1위 |
| **mxbai-embed-large** | 335M | SOTA 임베딩, mixedbread.ai |
| **bge-m3** | 567M | 다국어, 멀티기능, BAAI |
| **all-minilm** | 22M, 33M | 초경량 문장 임베딩 |
| **snowflake-arctic-embed** | 22M~335M | Snowflake 최적화 |

---

## 3. Ollama Cloud vs 로컬 설치

### ☁️ Ollama Cloud 모드

Ollama는 2024~2026년 사이에 **Cloud 모델** 기능을 추가했다. 로컬에 모델을 설치하지 않고, `cloud` 태그가 붙은 모델을 동일한 Ollama API로 호출한다.

**Cloud 전용 주요 모델 (2026-03 기준):**

| 모델명 | 특징 | 추천 용도 |
|--------|------|---------|
| **kimi-k2.5** | 네이티브 멀티모달, 에이전트, instant+thinking | OpenClaw 추천 #1 |
| **minimax-m2.5** | 빠른 코딩+생산성 | OpenClaw 추천 #2 |
| **glm-5** | 744B MoE (40B 활성), 복잡한 시스템 엔지니어링 | OpenClaw 추천 #3 |
| **glm-4.7** | 코딩 강화 | 개발 작업 |
| **deepseek-v3.2** | 고효율 추론+에이전트 | 복잡한 추론 |
| **qwen3-next** | 80B, 파라미터 효율 최적화 | 균형잡힌 성능 |
| **nemotron-3-super** | NVIDIA, 120B MoE (12B 활성), 멀티에이전트 | 복잡한 에이전트 |
| **gpt-oss** | OpenAI 오픈웨이트, 20B/120B | 범용 강력 모델 |
| **gemma3** | cloud 옵션 있음 | Google 공식 |

---

### ⚖️ Cloud vs 로컬: 비교표

| 항목 | Cloud 모드 | 로컬 설치 |
|------|-----------|---------|
| **하드웨어 요구** | 없음 | GPU/VRAM 필요 |
| **비용** | API 사용료 발생 | 전기비만 |
| **프라이버시** | 데이터가 외부 서버 전송 | 완전 로컬, 데이터 유출 없음 |
| **성능** | 최신 대형 모델 사용 가능 | 하드웨어에 제한 |
| **오프라인** | 불가 | 가능 |
| **지연시간** | 네트워크 의존 | GPU 성능에 따라 빠를 수 있음 |
| **컨텍스트** | 최대값 자동 설정 | VRAM에 따라 제한 |
| **설치 용이성** | 즉시 사용 | 모델 다운로드 필요 |
| **모델 크기** | 제한 없음 (671B 등) | VRAM 제한 |

---

### 💡 언제 어떤 걸 써야 하냥?

**Cloud 모드 선택 시:**
- 강력한 GPU가 없을 때
- 최신/최대 파라미터 모델이 필요할 때
- 빠른 시작이 우선일 때
- 멀티모달 에이전트 작업 (kimi-k2.5 등)

**로컬 모드 선택 시:**
- 개인정보 민감한 데이터 처리 시
- 인터넷 없는 환경
- 반복적인 쿼리로 비용 절감 필요
- GPU 보유 (RTX 3080 이상 권장)

---

## 4. 모델 추천 Top 10 (OpenClaw 통합 기준)

OpenClaw는 **최소 64k 컨텍스트 창** 권장. 도구 호출(tool calling) 지원 모델 우선.

### 🏆 Top 10 권장 모델

| 순위 | 모델명 | 크기 | Tool Calling | 컨텍스트 | 특징 |
|------|--------|------|-------------|--------|------|
| **1** | `kimi-k2.5:cloud` | cloud | ✅ | 최대 | 멀티모달+에이전트, OpenClaw 공식 추천 #1 |
| **2** | `minimax-m2.5:cloud` | cloud | ✅ | 최대 | 빠른 코딩+생산성, OpenClaw 공식 추천 #2 |
| **3** | `glm-5:cloud` | 744B MoE | ✅ | 최대 | 복잡한 추론+코딩, OpenClaw 공식 추천 #3 |
| **4** | `qwen3:14b` | ~9GB | ✅ | 128K | 로컬 최고 균형, thinking 모드 지원 |
| **5** | `qwen3:32b` | ~20GB | ✅ | 128K | 고성능 로컬, 수학/코딩 강력 |
| **6** | `glm-4.7-flash` | ~25GB VRAM | ✅ | 최대 | 로컬 추론+코딩, OpenClaw 공식 로컬 추천 |
| **7** | `deepseek-r1:14b` | ~9GB | ✅ | 128K | 추론 특화, thinking 모드 |
| **8** | `qwen2.5-coder:14b` | ~9GB | ✅ | 128K | 코딩 전용 최적화 |
| **9** | `llama3.3:70b` | ~43GB | ✅ | 128K | 405B급 성능, 강력한 범용 |
| **10** | `gemma3:12b` | ~8GB | ✅ | 128K | 비전+언어, Google 공식 |

---

### 📦 모델 크기 vs 하드웨어 요구사항

| 모델 파라미터 | 대략적 VRAM 필요 | 권장 GPU |
|-------------|----------------|---------|
| 1B~3B | 2~4 GB | GTX 1060 이상 |
| 7B~8B | 5~8 GB | RTX 3060 이상 |
| 13B~14B | 8~10 GB | RTX 3080 이상 |
| 30B~32B | 18~22 GB | RTX 3090 / 4080 이상 |
| 70B | 40~48 GB | RTX 4090 × 2 또는 A100 |
| 671B+ | 400GB+ | 다중 A100/H100 |

> **Cloud 모델**: 하드웨어 요구 없음, API 키만 있으면 됨

---

### 🔧 Tool Calling 지원 모델 (OpenClaw에서 핵심!)

OpenClaw는 도구 호출을 적극 활용하므로, `tools` 태그 모델이 필수다.

**Tool Calling 지원 확인된 모델:**
- ✅ llama3.1, llama3.2, llama3.3
- ✅ qwen2.5, qwen3, qwen2.5-coder, qwen3-coder
- ✅ mistral, mistral-nemo, mistral-small
- ✅ deepseek-r1 (일부 크기)
- ✅ smollm2
- ✅ granite3.1-moe
- ✅ devstral-small-2, devstral-2 (cloud)
- ✅ kimi-k2.5, glm-5, minimax-m2.5 (cloud)
- ✅ gpt-oss (cloud)
- ✅ nemotron-3-super/nano (cloud)

---

## 5. 사용법 및 베스트 프랙티스

### 📥 모델 다운로드 및 실행

```bash
# 모델 다운로드
ollama pull qwen3:14b
ollama pull deepseek-r1:14b
ollama pull llama3.3:70b

# 모델 실행 (대화형)
ollama run qwen3:14b

# Cloud 모델 실행
ollama run kimi-k2.5:cloud

# 모델 목록 확인
ollama list

# 실행 중인 모델 확인
ollama ps

# 모델 삭제
ollama rm qwen3:14b
```

### ⚙️ 컨텍스트 길이 설정

```bash
# 환경변수로 설정 (권장: OpenClaw용 64k 이상)
OLLAMA_CONTEXT_LENGTH=65536 ollama serve

# 현재 모델 컨텍스트/GPU 사용 확인
ollama ps
# 출력 예시:
# NAME             ID              SIZE      PROCESSOR    CONTEXT    UNTIL
# gemma3:latest    a2af6cc3eb7f    6.6 GB    100% GPU     65536      2분 후
```

**VRAM 기준 기본 컨텍스트:**
- < 24 GB VRAM → 4k 컨텍스트
- 24~48 GB VRAM → 32k 컨텍스트
- ≥ 48 GB VRAM → 256k 컨텍스트

### 🌐 API 사용 (OpenAI 호환)

```bash
# REST API (curl)
curl http://localhost:11434/api/chat -d '{
  "model": "qwen3:14b",
  "messages": [{"role": "user", "content": "안녕냥?"}],
  "stream": false
}'

# Python
pip install ollama
from ollama import chat
response = chat(model='qwen3:14b', messages=[
    {'role': 'user', 'content': '안녕냥?'}
])
print(response.message.content)
```

### 🚀 최적화 팁

1. **GPU 전용 실행 확보**: `ollama ps`에서 `PROCESSOR` 칼럼이 `100% GPU`인지 확인. CPU 오프로드는 성능 급감.
2. **컨텍스트 창 적절히 설정**: 필요 이상으로 크게 설정하면 VRAM 낭비. 에이전트/RAG는 64k, 일반 대화는 4k~8k.
3. **모델 크기 선택**: VRAM의 80% 이하로 사용하는 모델 선택. 여유 없으면 CPU 오프로드 발생.
4. **Quantization 활용**: `:q4_0`, `:q8_0` 등 양자화 버전으로 VRAM 절약.
   ```bash
   ollama pull qwen3:32b-q4_0  # 4-bit 양자화, VRAM 절반
   ```
5. **Cloud 모델 혼합**: Minions 아키텍처 — 로컬 소형 모델(스크리닝) + 클라우드 대형 모델(복잡한 추론) 조합.

---

## 6. OpenClaw와의 통합

### 🔗 공식 통합

Ollama README에 OpenClaw가 **공식 통합 파트너**로 명시되어 있다. `ollama launch openclaw` 명령어로 자동 설치/설정 가능.

```bash
# OpenClaw 자동 설치+설정
ollama launch openclaw

# 특정 모델로 직접 시작
ollama launch openclaw --model kimi-k2.5:cloud

# 모델만 변경 (게이트웨이 재시작)
ollama launch openclaw --config
```

### ⚙️ OpenClaw 설정에서의 Ollama

**모델 선택 방법:**
1. `ollama launch openclaw` 실행 시 모델 선택기에서 로컬/클라우드 선택
2. 선택한 모델이 OpenClaw의 primary 모델로 설정됨
3. 게이트웨이가 백그라운드에서 자동 시작

**공식 추천 모델 (OpenClaw 문서 기준):**

| 구분 | 모델 | 특징 |
|------|------|------|
| Cloud #1 | `kimi-k2.5:cloud` | 멀티모달 추론 + 서브에이전트 |
| Cloud #2 | `minimax-m2.5:cloud` | 빠른 코딩 + 실세계 생산성 |
| Cloud #3 | `glm-5:cloud` | 추론 + 코드 생성 |
| Local | `glm-4.7-flash` | 로컬 추론 + 코드 (~25GB VRAM) |

### ⚠️ OpenClaw에서 Ollama 사용 시 주의사항

1. **컨텍스트 창 필수**: 최소 **64k 토큰** 컨텍스트 권장 (기본값은 더 작음)
   ```bash
   OLLAMA_CONTEXT_LENGTH=65536 ollama serve
   ```

2. **Tool Calling 필수**: OpenClaw는 도구 호출에 의존하므로, `tools` 태그 모델만 사용할 것

3. **로컬 모델 한계**: 복잡한 에이전트 작업에는 Cloud 모델이 우세. 특히 `kimi-k2.5:cloud`가 서브에이전트 기능에 최적화됨.

4. **VRAM 부족 시**: Cloud 모델로 전환하거나, 소형 양자화 모델(qwen3:8b-q4) 사용

5. **이전 이름 호환**: `ollama launch clawdbot`도 동작 (이전 명칭 호환 유지)

---

## 7. 요약 및 권장사항

### 🎯 상황별 최적 선택

```
주인님에게 맞는 셋업 추천냥:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🖥️  GPU 없거나 약한 경우
   → kimi-k2.5:cloud 또는 minimax-m2.5:cloud
   → 설치: ollama launch openclaw --model kimi-k2.5:cloud

💻  RTX 3080 (10GB VRAM) 보유
   → qwen3:8b (도구 호출 + thinking)
   → deepseek-r1:8b (추론 특화)

🚀  RTX 3090/4090 (24GB VRAM) 보유
   → qwen3:32b (최강 로컬 범용)
   → glm-4.7-flash (OpenClaw 공식 로컬 추천)

🏋️  A100/H100 보유 (서버급)
   → llama3.3:70b (범용 최강)
   → deepseek-r1:70b (추론 최강)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 📌 핵심 요약

| 항목 | 결론 |
|------|------|
| **OpenClaw 공식 추천** | `kimi-k2.5:cloud`, `minimax-m2.5:cloud`, `glm-5:cloud` |
| **로컬 Best (코딩)** | `qwen3:14b` 또는 `qwen2.5-coder:14b` |
| **로컬 Best (범용)** | `qwen3:32b` (VRAM 20GB 이상) |
| **로컬 Best (추론)** | `deepseek-r1:14b` |
| **비전 필요 시** | `llama3.2-vision:11b` 또는 `gemma3:12b` |
| **초소형 (8GB RAM)** | `qwen3:4b` 또는 `gemma3:4b` |
| **필수 설정** | `OLLAMA_CONTEXT_LENGTH=65536` |

### 🚨 중요한 제약사항

- **컨텍스트 64k 미만 시 에이전트 성능 저하**: OpenClaw가 프롬프트/도구 결과를 많이 축적하기 때문
- **Tool Calling 없는 모델 비호환**: OpenClaw의 핵심 기능이 마비됨
- **Cloud 모델 = 데이터 외부 전송**: 민감한 데이터 처리 시 로컬 모델 사용 권장
- **로컬 대형 모델 (70B+)**: CPU 오프로드 발생 시 속도 급격히 저하, GPU 전용 실행 필요

---

*이 리포트는 2026-03-18 기준으로 작성되었으며, ollama.com 및 docs.ollama.com에서 수집한 정보를 기반으로 함.*
