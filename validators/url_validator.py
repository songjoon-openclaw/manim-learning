import re


def validate_url(url: str) -> bool:
    if not isinstance(url, str) or not url:
        return False
    
    # URL regex pattern: http(s)://domain(:port)?(/path)?(?query)?
    # Domain: alphanumeric and hyphens, multiple levels with dots
    # TLD: 2-6 characters (required)
    url_pattern = r'^https?:\/\/[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*\.[a-zA-Z0-9]{2,6}(:\d+)?(\/[^\s]*)?(\?[^\s]*)?$'
    
    return bool(re.match(url_pattern, url))
