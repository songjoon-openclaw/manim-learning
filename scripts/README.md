# Scripts 🔧

자동화 스크립트들.

## 완성된 스크립트

### ✅ TDD Review Loop
- **파일**: `tdd_review_loop.py`
- **용도**: Gemini를 사용한 TDD 자동 검증 및 개선
- **기능**:
  - 테스트 파일 읽기
  - 초기 구현 생성 (Gemini)
  - 테스트 실행
  - 실패 시 자동 개선 (최대 3회)
  - 최종 결과 저장
- **크기**: 336줄
- **사용**: `python3 scripts/tdd_review_loop.py --test_file validators/test_email.py`

### ✅ Token Tracker
- **파일**: `token_tracker.py`
- **용도**: Claude/Gemini 토큰 사용량 추적
- **기능**:
  - 매 호출마다 토큰 기록
  - 일일 사용량 정리
  - 세션별 비용 계산
  - CSV 내보내기
- **사용**: 자동 호출 또는 `python3 scripts/token_tracker.py --task "작업명" --tokens 5000`

## 다음 스크립트

### 준비 중
- [ ] **Batch Validator** - 여러 파일 한 번에 검증
- [ ] **Auto Documenter** - 코드에서 자동 README 생성
- [ ] **Git Auto Commit** - 작업 완료 시 자동 커밋
- [ ] **Daily Report** - 일일 작업 요약 생성
- [ ] **Cron Job Manager** - Cron 작업 관리 UI

## 사용 팁

### TDD Review Loop
```bash
# 테스트 파일에서 구현 자동 생성
python3 scripts/tdd_review_loop.py --test_file validators/test_email.py

# 결과 확인
cat validators/email_validator.py
```

### Token Tracker
```bash
# 현재까지의 사용량 확인
python3 scripts/token_tracker.py --show_summary

# 작업 로깅
python3 scripts/token_tracker.py --task "YouTube TDD" --tokens 3000

# 내보내기
python3 scripts/token_tracker.py --export csv
```

---

**모든 스크립트는 자동화로 생산성을 3배 향상시킵니다.** 🚀
