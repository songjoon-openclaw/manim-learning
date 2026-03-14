import re


def validate_korean_name(name: str) -> bool:
    if not isinstance(name, str):
        return False
    
    # Check length: 2 to 4 characters
    if not (2 <= len(name) <= 4):
        return False
    
    # Check if all characters are Korean Hangul
    # Unicode range for Hangul Syllables is U+AC00 to U+D7A3
    # The regex pattern matches 2 to 4 Hangul characters from this range.
    # The ^ and $ ensure the entire string matches the pattern.
    if not re.fullmatch(r'[\uac00-\ud7a3]{2,4}', name):
        return False
        
    return True
