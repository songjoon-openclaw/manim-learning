import re


def validate_email(email: str) -> bool:
    if not isinstance(email, str) or not email:
        return False
    
    # Reject spaces anywhere in the email
    if ' ' in email:
        return False

    # Basic structure check: exactly one '@' symbol
    if email.count('@') != 1:
        return False
    
    local, domain = email.split('@')
    
    # Validate local part
    # Must not be empty, start/end with dot, or contain consecutive dots
    if not local or local.startswith('.') or local.endswith('.') or '..' in local:
        return False
    # Local: alphanumeric, dots, hyphens, underscores
    if not re.match(r'^[a-zA-Z0-9._-]+$', local):
        return False
    
    # Validate domain part
    # Must not be empty, start/end with dot, or start/end with hyphen
    if not domain or domain.startswith('.') or domain.endswith('.') or domain.startswith('-') or domain.endswith('-'):
        return False
    
    # Domain must contain at least one dot for a TLD
    if '.' not in domain:
        return False
    
    parts = domain.split('.')
    # Ensure no empty parts (e.g., "a..b.com" or ".com")
    if not all(parts):
        return False
    
    # Validate each domain part: alphanumeric, hyphens only
    # TLD is the last part, its length will be checked separately
    for part in parts[:-1]:  # Iterate through all parts except the TLD
        if not re.match(r'^[a-zA-Z0-9-]+$', part) or part.startswith('-') or part.endswith('-'):
            return False
    
    # Validate TLD (last part of the domain)
    tld = parts[-1]
    # TLD must be purely alphabetic and 2-6 characters long
    if not re.match(r'^[a-zA-Z]+$', tld) or not (2 <= len(tld) <= 6):
        return False
    
    return True
