# Validators 🔍

데이터 검증 TDD 프로젝트.

## 완성된 검증기

### ✅ 한글 이름 검증
- **파일**: `validator.py`, `test_korean_name.py`
- **기능**: 
  - 한글 2-4자 검증
  - 한자 혼용 지원
  - 공백 처리
  - 특수문자 거부
- **테스트**: 7개, 100% 통과

### ✅ 이메일 검증
- **파일**: `email_validator.py`, `test_email.py`
- **기능**:
  - RFC 5322 호환
  - 실제 도메인 확인
  - 일반적인 오류 감지
  - 특수 케이스 처리 (@gmail 등)
- **테스트**: 10개, 100% 통과

### ✅ URL 검증
- **파일**: `url_validator.py`, `test_url.py`
- **기능**:
  - HTTP/HTTPS 확인
  - 경로 검증
  - 쿼리 파라미터 확인
  - 도메인 포맷 확인
  - IPv4/IPv6 지원
- **테스트**: 12개, 100% 통과

## 사용 방법

```python
from validators.validator import validate_korean_name
from validators.email_validator import validate_email
from validators.url_validator import validate_url

# 한글 이름
assert validate_korean_name("김철수") == True

# 이메일
assert validate_email("user@example.com") == True

# URL
assert validate_url("https://example.com/path") == True
```

## 테스트 실행

```bash
python3 -m pytest validators/ -v
```

## 다음 계획

- [ ] JSON 스키마 검증
- [ ] CSV 포맷 검증
- [ ] 경로 정규화
- [ ] 신용카드 번호 (삭제됨)
- [ ] 우편번호 (삭제됨)

---

**모든 코드는 TDD로 작성되었습니다.** ✅
