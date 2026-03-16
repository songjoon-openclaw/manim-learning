# OpenClaw 고급 기능 (Gemini 정리) 🚀

웹 문서 + Gemini로 정리한 OpenClaw의 고급 기능들.

---

## 🔧 OpenClaw 추가 기능

### 1️⃣ Docker 배포 (선택사항, containerized gateway)
- **용도**: OpenClaw를 Docker 컨테이너 내에서 실행하여 격리된 환경 구성
- **설정**: Docker + Docker Compose 설치. 2GB 이상 RAM 필요
- **명령어**:
```bash
./docker-setup.sh
docker-compose up -d
```

**장점:**
- 호스트 시스템 격리
- VPS/클라우드 배포 용이
- 버전 관리 간편

---

### 2️⃣ Web Tools (웹 검색 & 페이지 추출)
- **web_search**: 웹 검색 (Brave/Gemini/Grok)
- **web_fetch**: HTTP GET + HTML → Markdown/Text 추출
- **용도**: 에이전트의 정보 수집 능력 강화

**지원 검색 엔진:**

| 엔진 | API 키 | 특징 |
|------|--------|------|
| Brave Search | `BRAVE_API_KEY` | 구조화된 결과, LLM 모드 |
| Gemini | `GEMINI_API_KEY` | AI 합성 답변 + 인용 |
| Grok | `XAI_API_KEY` | xAI 웹 그라운딩 |
| Perplexity | 토큰 필요 | AI 요약 결과 |

**사용 예:**
```python
from openclaw.tools import web_search, web_fetch

# 웹 검색
results = web_search("최신 AI 기술 동향")

# 웹 페이지 추출
content = web_fetch("https://example.com")

# 특정 엔진 사용
gemini_results = web_search("query", engine="gemini")
```

---

### 3️⃣ Browser 자동화 (Playwright/Selenium)
- **용도**: JS 실행, 로그인, 복잡한 웹 상호작용 필요 시
- **라이브러리**: Playwright (권장) / Selenium
- **사용 사례**: 로그인 자동화, 폼 제출, JS 렌더링 필요 페이지

**예시 (Playwright):**
```python
from playwright.sync_api import sync_playwright

def automate_login(url, username, password):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        page.fill("#username", username)
        page.fill("#password", password)
        page.click("#loginButton")
        page.wait_for_selector(".dashboard")
        browser.close()

def run_javascript(url, js_code):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        result = page.evaluate(js_code)
        browser.close()
    return result
```

---

### 4️⃣ 에이전트 샌드박싱 (Docker 격리)
- **용도**: 에이전트 실행 환경을 Docker로 격리하여 보안 강화
- **이점**: 호스트 시스템 보호, 리소스 제한, 권한 제어

**설정 (docker-compose.yml):**
```yaml
services:
  agent_alpha:
    build: ./agent_worker
    environment:
      - AGENT_ID=alpha
      - API_KEY=${AGENT_ALPHA_API_KEY}
    read_only: true              # 파일 쓰기 제한
    cap_drop:
      - ALL                       # 모든 권한 제거
    networks:
      - agent_network
    resource_limits:
      cpus: '1'
      memory: 512M
```

**실행:**
```bash
docker-compose up -d agent_alpha
```

---

### 5️⃣ Security Hardening (방화벽 & 네트워크)
- **목표**: OpenClaw 시스템의 전반적 보안 강화

#### UFW 방화벽 설정 (Ubuntu)
```bash
sudo ufw enable
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp         # SSH
sudo ufw allow 8000/tcp       # OpenClaw API
sudo ufw allow 3001/tcp       # OpenClaw Gateway
```

#### Docker 네트워크 격리
```bash
# 네트워크 생성
docker network create openclaw_backend_net
docker network create openclaw_frontend_net

# docker-compose.yml (부분)
services:
  openclaw_api:
    networks:
      - openclaw_backend_net
  
  openclaw_gateway:
    ports:
      - "80:80"
    networks:
      - openclaw_frontend_net
      - openclaw_backend_net

networks:
  openclaw_backend_net:
    driver: bridge
  openclaw_frontend_net:
    driver: bridge
```

#### 네트워크 노출 보안
```bash
# bind mode 설정 (0.0.0.0 대신 lan/loopback 사용)
# docker-compose.yml
services:
  gateway:
    environment:
      - GATEWAY_BIND=loopback  # 로컬만 접근 (또는 lan)
```

---

## 🎯 설정 선택 기준

### Docker 필요?
```
✅ YES if:
  - VPS/클라우드 배포
  - 고립된 테스트 환경
  - 버전 관리 중요

❌ NO if:
  - 개인 기기, 로컬 개발
  - 빠른 iteration 필요
```

### Web Tools 필요?
```
✅ YES if:
  - 실시간 정보 수집
  - 웹 스크래핑 필요
  - 뉴스/주식 모니터링

❌ NO if:
  - 로컬 정보만 필요
  - 사내 DB 쿼리만
```

### Browser 자동화 필요?
```
✅ YES if:
  - 로그인 필수
  - JS 렌더링 필요
  - 폼/버튼 상호작용

❌ NO if:
  - 정적 페이지만
  - API 사용 가능
```

### 샌드박싱 필요?
```
✅ YES if:
  - 신뢰할 수 없는 에이전트
  - 프로덕션 환경
  - 리소스 제한 필요

❌ NO if:
  - 자신의 코드만 실행
  - 개발 환경
```

### Security Hardening 필요?
```
✅ YES if:
  - 공개 인터넷 노출
  - 민감한 데이터
  - 프로덕션 환경

❌ NO if:
  - 로컬/LAN만
  - 프라이빗 네트워크
  - 테스트 환경
```

---

## 🚀 통합 구성 예시 (Full Stack)

```yaml
# docker-compose.yml (프로덕션 레디)
version: '3.8'

services:
  # Gateway (Web 노출)
  gateway:
    build: .
    ports:
      - "80:80"
    environment:
      - GATEWAY_BIND=lan
      - API_KEY=${OPENAI_API_KEY}
    networks:
      - frontend_net
      - backend_net
    restart: always

  # Agent (격리된 샌드박스)
  agent_main:
    build: ./agents
    environment:
      - AGENT_ID=main
    read_only: true
    cap_drop:
      - ALL
    networks:
      - backend_net
    resource_limits:
      cpus: '1'
      memory: 512M

  # 데이터베이스 (백엔드 전용)
  postgres:
    image: postgres:15
    environment:
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    networks:
      - backend_net
    volumes:
      - postgres_data:/var/lib/postgresql/data

networks:
  frontend_net:
    driver: bridge
  backend_net:
    driver: bridge
    internal: true  # 외부 접근 불가

volumes:
  postgres_data:
```

---

## 📋 체크리스트 (배포 전)

```
Docker:
[ ] Docker + Docker Compose 설치
[ ] 2GB 이상 RAM 확인
[ ] ./docker-setup.sh 실행

Web Tools:
[ ] API 키 설정 (Brave/Gemini/Grok)
[ ] 환경변수 (.env) 저장
[ ] 캐시 TTL 설정 (15분 기본)

Browser Automation:
[ ] Playwright/Selenium 설치
[ ] 로그인 정보 환경변수화
[ ] Headless 모드 설정

Sandboxing:
[ ] 에이전트별 Dockerfile
[ ] 리소스 제한 설정
[ ] 권한 최소화 (cap_drop)

Security:
[ ] UFW 방화벽 활성화
[ ] 포트 화이트리스트 설정
[ ] Docker 네트워크 격리
[ ] bind mode = loopback/lan
[ ] 정기 업데이트 계획
```

---

**Gemini로 정리한 OpenClaw 고급 기능!** ✨
