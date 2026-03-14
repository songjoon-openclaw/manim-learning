import re
from email_validator import validate_email

def test_valid_emails():
    assert validate_email('user@example.com') is True
    assert validate_email('john.doe@company.co.kr') is True
    assert validate_email('a@b.co') is True
    assert validate_email('test_123@test-domain.com') is True

def test_invalid_emails():
    assert validate_email('@example.com') is False
    assert validate_email('user@') is False
    assert validate_email('user@.com') is False
    assert validate_email('user..name@example.com') is False
    assert validate_email('user@exam ple.com') is False
    assert validate_email('user@@example.com') is False
    assert validate_email('.user@example.com') is False
    assert validate_email('user.@example.com') is False
    assert validate_email('user@-example.com') is False
    assert validate_email('user@example-.com') is False
