# Google Calendar Integration Setup
> Created: 2026-03-18

## 현재 상태 요약

| 항목 | 상태 |
|------|------|
| Google Cloud 프로젝트 | ✅ gcallog (기존) |
| google-api-python-client | ✅ uv run으로 설치 가능 |
| OAuth2 클라이언트 시크릿 | ❌ **아직 미설정** (수동 설정 필요) |
| 토큰 파일 | ❌ 아직 없음 (OAuth 완료 후 생성됨) |
| 통합 스크립트 | ✅ 생성됨 |

---

## 1단계: Google Cloud Console 설정 (한 번만)

### Calendar API 활성화
1. https://console.cloud.google.com/apis/library 접속
2. 프로젝트: `gcallog` 선택
3. "Google Calendar API" 검색 → **사용 설정**

### OAuth2 클라이언트 생성
1. https://console.cloud.google.com/apis/credentials 접속
2. **+ 사용자 인증 정보 만들기** → **OAuth 클라이언트 ID**
3. 애플리케이션 유형: **데스크톱 앱**
4. 이름: `openclaw-gcal` (아무거나 OK)
5. **만들기** 클릭
6. JSON 다운로드 버튼 클릭
7. 다운로드된 파일을 **정확히 이 경로에 저장**:
   ```
   ~/.openclaw/credentials/gcal_client_secret.json
   ```

### (선택) OAuth 동의 화면 설정
- 테스트 모드로 쓸 경우 본인 Google 계정을 "테스트 사용자"에 추가
- 외부 공개 앱으로 배포하면 검수 필요 (개인 사용 시 불필요)

---

## 2단계: 최초 인증 (토큰 발급)

```bash
cd /home/node/.openclaw/workspace/tools/gcal
uv run \
  --with google-auth \
  --with google-auth-oauthlib \
  --with google-auth-httplib2 \
  --with google-api-python-client \
  gcal.py calendars
```

- 브라우저가 열리며 Google 로그인 창이 표시됨
- 본인 구글 계정으로 로그인 + 캘린더 권한 허용
- 완료 후 토큰이 `~/.openclaw/credentials/gcal_token.json`에 저장됨
- 이후 자동 갱신 (재로그인 불필요)

---

## 3단계: 사용법

### 편의 래퍼 스크립트
```bash
/home/node/.openclaw/workspace/tools/gcal/gcal_wrapper.sh [command] [args]
```

### 커맨드 예시

#### 다음 7일 일정 보기
```bash
./gcal_wrapper.sh list --days 7
```

#### 다음 30일, 최대 20개
```bash
./gcal_wrapper.sh list --days 30 --max 20
```

#### 키워드로 검색
```bash
./gcal_wrapper.sh list --query "회의"
./gcal_wrapper.sh list --query "meeting"
```

#### JSON 출력 (파이프 가공용)
```bash
./gcal_wrapper.sh list --json
```

#### 캘린더 목록 보기
```bash
./gcal_wrapper.sh calendars
```

#### 이벤트 생성
```bash
./gcal_wrapper.sh create "팀 미팅" "2026-03-19T14:00:00+09:00" "2026-03-19T15:00:00+09:00" \
  --description "주간 동기화" \
  --location "회의실 3"
```

#### 이벤트 삭제
```bash
./gcal_wrapper.sh delete EVENT_ID_HERE
```

---

## Python에서 직접 사용

```python
# uv run 환경에서
import sys
sys.path.insert(0, "/home/node/.openclaw/workspace/tools/gcal")

from gcal import list_events, create_event, delete_event, list_calendars

# 다음 7일 일정
events = list_events(days_ahead=7)
for e in events:
    print(e["summary"], e["start"])

# 이벤트 생성
new_event = create_event(
    summary="OpenClaw 자동 생성 이벤트",
    start_dt="2026-03-20T10:00:00+09:00",
    end_dt="2026-03-20T11:00:00+09:00",
    description="OpenClaw에서 자동으로 생성됨"
)
print("생성됨:", new_event["htmlLink"])
```

---

## 파일 경로 정리

| 파일 | 경로 | 설명 |
|------|------|------|
| 메인 스크립트 | `tools/gcal/gcal.py` | Python API 함수 + CLI |
| 래퍼 스크립트 | `tools/gcal/gcal_wrapper.sh` | uv run 래핑 |
| 클라이언트 시크릿 | `~/.openclaw/credentials/gcal_client_secret.json` | **수동 저장 필요** |
| OAuth 토큰 | `~/.openclaw/credentials/gcal_token.json` | 최초 인증 후 자동 생성 |

---

## OpenClaw Skill에서 통합 방법

`HEARTBEAT.md`에 다음 추가하면 정기적으로 일정 확인 가능:
```markdown
## 캘린더 확인
- 매일 아침: 오늘/내일 일정 확인
- 명령: /home/node/.openclaw/workspace/tools/gcal/gcal_wrapper.sh list --days 2
```

---

## 제한사항 & 주의사항

1. **브라우저 필요**: OAuth2 최초 인증 시 로컬 브라우저에서 Google 계정 로그인 필요
   - 서버 환경에서는 Service Account 방식 고려 (캘린더를 Service Account에 공유해야 함)
2. **토큰 보안**: `gcal_token.json`은 접근 권한 있음 → `.gitignore`에 이미 포함되어야 함
3. **스코프**: 현재 `calendar` (읽기+쓰기) — 읽기 전용은 `calendar.readonly`로 변경 가능
4. **할당량**: Google Calendar API는 free tier로 충분 (하루 1M 요청)
5. **토큰 만료**: refresh_token이 있으면 자동 갱신; 없으면 재인증 필요

---

## Service Account 방식 (서버 환경용, 선택사항)

브라우저 없이 서버에서 쓰려면:
1. GCP Console → IAM → 서비스 계정 생성
2. JSON 키 다운로드 → `~/.openclaw/credentials/gcal_service_account.json`
3. Google Calendar 설정에서 해당 서비스 계정 이메일을 캘린더에 공유
4. `gcal.py` 상단의 인증 방식을 service account로 교체

```python
from google.oauth2 import service_account
creds = service_account.Credentials.from_service_account_file(
    "~/.openclaw/credentials/gcal_service_account.json",
    scopes=SCOPES
)
```
