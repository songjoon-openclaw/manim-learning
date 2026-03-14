import pytest
from validator import validate_korean_name


def test_valid_names():
    assert validate_korean_name('홍길동') is True
    assert validate_korean_name('김철수') is True
    assert validate_korean_name('이순신') is True
    assert validate_korean_name('박영희') is True
    assert validate_korean_name('최민수') is True
    assert validate_korean_name('차범근') is True
    assert validate_korean_name('한가람') is True
    assert validate_korean_name('강아지') is True
    assert validate_korean_name('하늘') is True


def test_invalid_length_too_short():
    assert validate_korean_name('김') is False
    assert validate_korean_name('이') is False


def test_invalid_length_too_long():
    assert validate_korean_name('이순신장군') is False
    assert validate_korean_name('대한민국만세') is False
    assert validate_korean_name('아름다운강산') is False


def test_invalid_characters_non_korean():
    assert validate_korean_name('Kim') is False
    assert validate_korean_name('Lee') is False
    assert validate_korean_name('홍길동123') is False
    assert validate_korean_name('홍길동!') is False
    assert validate_korean_name('홍길동abc') is False
    assert validate_korean_name('漢字') is False  # Chinese characters
    assert validate_korean_name('ひらがな') is False  # Japanese hiragana
    assert validate_korean_name('カタカナ') is False  # Japanese katakana


def test_invalid_characters_with_spaces():
    assert validate_korean_name('이순신 ') is False
    assert validate_korean_name(' 이순신') is False
    assert validate_korean_name('이 순신') is False
    assert validate_korean_name(' 홍 길 동 ') is False


def test_empty_string():
    assert validate_korean_name('') is False


def test_none_input():
    assert validate_korean_name(None) is False
