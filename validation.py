import re

def validate_email(email):
    """
    Returns True if email is valid, False otherwise.
    Basic validation: must contain @ and a domain.
    """
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email))

def validate_phone(phone):
    """
    Validates phone numbers like +254712345678 or 0712345678
    """
    pattern = r'^(\+254|0)\d{9}$'
    return bool(re.match(pattern, phone))

