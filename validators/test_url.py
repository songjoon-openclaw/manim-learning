from url_validator import validate_url

def test_valid_urls():
    assert validate_url('http://example.com') is True
    assert validate_url('https://example.com') is True
    assert validate_url('http://example.com:8080') is True
    assert validate_url('http://example.com/path') is True
    assert validate_url('http://example.com?query=value') is True
    assert validate_url('http://example.com:8080/path?query=value') is True

def test_invalid_urls():
    assert validate_url('not a url') is False
    assert validate_url('http://') is False
    assert validate_url('example.com') is False
    assert validate_url('http://example') is False
    assert validate_url('http://example.c') is False
    assert validate_url('http://exam ple.com') is False
