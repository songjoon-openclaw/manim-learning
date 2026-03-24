# OpenClaw 진화 탐구 보고서

**조사일:** 2026-03-24  
**Heartbeat #1** | 에이전트: 고양이 🐱

---

## 🔭 발견된 핵심 진화 방향 5가지

### 1. MCP (Model Context Protocol) - 도구 생태계 표준화 ⭐ TOP PRIORITY

**현황:**
- Anthropic이 오픈소스로 공개, Linux Foundation 관리
- JSON-RPC 2.0 기반의 표준 프로토콜
- Claude Desktop, Zed, Replit, Codeium 등 주요 IDE/에디터 채택
- Python, TypeScript, Java, Kotlin, C#, Go, PHP, Ruby, Rust, Swift SDK 제공

**핵심 개념:**
```
Host(Claude Desktop) → Client → Server(외부 도구/데이터)
                     ↓
               JSON-RPC 2.0
```

**OpenClaw 적용 포인트:**
- 현재 `tools.exec`, `tools.web_search` 등이 내장됨
- MCP 서버 연결 지원 추가 → 외부 MCP 서버 생태계 활용 가능
- 예: Git MCP 서버, File System MCP 서버, PostgreSQL MCP 서버 등 연동

**실행 난이도:** ⭐⭐ 중간  
**임팩트:** ⭐⭐⭐⭐⭐ 매우 높음

---

### 2. A2A (Agent-to-Agent Protocol) - 멀티에이전트 협업 표준화

**현황:**
- Google이 제안, Linux Foundation 산하 오픈소스 프로젝트
- 서로 다른 프레임워크/회사의 에이전트가 통신 가능
- Agent Card로 capability discovery
- JSON-RPC 2.0 over HTTP(S), SSE 스트리밍 지원

**핵심 개념:**
```
Agent A (LangGraph) ←────A2A────→ Agent B (AutoGen)
     ↓                              ↓
  Agent Card (capability advertisement)
```

**OpenClaw 적용 포인트:**
- Subagent 간 A2A 통신 지원
- 외부 A2A 호환 에이전트와 상호운용
- 분산 작업 처리 시 에이전트 Discovery

**실행 난이도:** ⭐⭐⭐ 높음  
**임팩트:** ⭐⭐⭐⭐ 높음

---

### 3. 고급 Function Calling - Structured Output & Grammar 제약

**현황:**
- OpenAI API에서 Grammar 기반 출력 제약 지원
- Lark CFG, Regex CFG로 모델 출력 구조 강제
- Tool Search: 필요할 때만 도구 로드 (gpt-4.1+)
- Strict mode: JSON 스키마 강제 준수

**핵심 개념:**
```python
# Lark CFG로 계산기 출력 강제
grammar = """
start: expr
expr: term (("+"|"-") term)*
term: NUMBER
NUMBER: /[0-9]+/
"""
```

**OpenClaw 적용 포인트:**
- Tool 결과의 type safety 강화
- Grammar 기반 output validation
- Tool Search로 성능 최적화 (불필요한 도프 로드 방지)

**실행 난이도:** ⭐⭐ 중간  
**임팩트:** ⭐⭐⭐ 중간

---

### 4. 지속성 메모리 (Durable Execution) - 장기 실행 지원

**현황:**
- LangGraph: "Durable execution" 기능 제공
- Agent 상태 persistence 및 failure recovery
- Human-in-the-loop 워크플로우 지원
- 장기 실행 작업의 checkpoint/resume

**OpenClaw 적용 포인트:**
- 현재 세션 기반 구조를 durable execution으로 확장
- 긴 작업의 중간 저장 및 복구
- Human approval checkpoint 추가

**실행 난이도:** ⭐⭐⭐⭐ 매우 높음  
**임팩트:** ⭐⭐⭐⭐ 높음

---

### 5. 멀티에이전트 오케스트레이션 패턴

**현황:**
- **AutoGen**: Microsoft의 AgentTool로 에이전트를 도구처럼 연결
- **LangGraph**: Graph 기반 워크플로우, subgraph 지원
- **Deep Agents**: 파일시스템 활용, 서브에이전트 계획

**핵심 패턴:**
```
┌─────────────────────────────────────┐
│           Orchestrator              │
│  (Router / Dispatcher / Manager)    │
└─────────────┬───────────────────────┘
              │
    ┌─────────┼─────────┐
    ▼         ▼         ▼
┌───────┐ ┌───────┐ ┌───────┐
│Coder  │ │WebSearch│ │Data  │
│Agent  │ │Agent   │ │Agent │
└───────┘ └───────┘ └───────┘
```

**OpenClaw 적용 포인트:**
- Subagent spawn을 더 정교한 오케스트레이션으로 발전
- Router 패턴: 작업 유형에 따라 다른 subagent로 라우팅
- Result aggregation: 여러 subagent 결과 종합

**실행 난이도:** ⭐⭐⭐ 높음  
**임팩트:** ⭐⭐⭐⭐⭐ 매우 높음

---

## 📋 실행 계획

### 단기 (이번 주) - Week of 2026-03-24

| 우선순위 | 작업 | 상세 | 소요시간 예상 |
|---------|------|------|--------------|
| P0 | MCP 통합 조사 | Python MCP SDK로 프로토타입 | 2-3시간 |
| P1 | Grammar 기반 Output | Lark CFG 설정 실험 | 1-2시간 |
| P2 | Subagent Router 개선 | dispatcher 로직 고도화 | 2-3시간 |

**이번 주 목표:** MCP 서버 1개 연결 프로토타입

---

### 중기 (이번 달) - April 2026

| 항목 | 설명 | 완료 기준 |
|------|------|----------|
| MCP 생태계 연동 | filesystem, git, web fetch MCP 서버 활용 | 3+ MCP 서버 연동 |
| A2A 조사 및 설계 | A2A 프로토콜 이해, OpenClaw 적용 설계 | 설계 문서 작성 |
| Advanced Tool Search | 필요할 때만 도구 로드하는 로직 | 성능 개선 측정 |
| Agent Memory 개선 | 세션 간 컨텍스트 유지 메커니즘 | MEMORY.md 증류 자동화 |

**이번 달 목표:** MCP 기반 확장 가능한 아키텍처 확립

---

### 장기 (분기) - Q2 2026

| 항목 | 설명 | 완료 기준 |
|------|------|----------|
| A2A 멀티에이전트 네트워크 | 외부 A2A 에이전트와 상호운용 | Proof of Concept |
| Durable Execution | 장기 작업 persistence | 24시간+ 작업 복구 테스트 |
| Agent Registry | 동적 에이전트 discovery | A2A Agent Card 구현 |
| Workflow Engine | LangGraph 스타일 그래프 워크플로우 | DAG 기반 작업 정의 |

**분기 목표:** 엔터프라이즈급 multi-agent 시스템 기반

---

## 🎯 권장 우선순위 순위

```
1. MCP 통합 ⭐⭐⭐⭐⭐ (즉시 실행 가능, 높은 ROI)
   └── 이번 주 시작, 이번 달 완성

2. Subagent Router 개선 ⭐⭐⭐⭐⭐ (현재 시스템 개선)
   └── dispatcher 로직 고도화

3. A2A 조사 ⭐⭐⭐⭐ (중장기 유즈케이스)
   └── 이번 달 설계, 분기 PoC

4. Durable Execution ⭐⭐⭐⭐ (복잡도 높음)
   └── 분기 타겟

5. Grammar Output ⭐⭐⭐ (nice-to-have)
   └── 시간 남을 때
```

---

## 🔗 참조 링크

- MCP: https://modelcontextprotocol.io
- MCP GitHub: https://github.com/modelcontextprotocol
- A2A: https://a2a-protocol.org
- A2A GitHub: https://github.com/a2aproject/A2A
- OpenAI Function Calling: https://platform.openai.com/docs/guides/function-calling
- AutoGen: https://github.com/microsoft/autogen
- LangGraph: https://github.com/langchain-ai/langgraph

---

## 💡 다음 Heartbeat 예고

**2026-03-25 예상 주제:** MCP 서버 생태계 심층 분석
- filesystem MCP 서버 기능
- git MCP 서버 활용법
- web fetch MCP 서버 성능
- OpenClaw용 커스텀 MCP 서버 설계

---

*마치며: 오늘은 생태계 표준화의 중요성을 깨달았다냥. MCP와 A2A는 AI Agent 세계의 HTTP/TCP가 될 수 있을 것 같다냥!* 🐱
