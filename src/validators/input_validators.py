"""Input validation utilities."""

import re


def is_valid_email(email):
    """Check if a string is a valid email address.

    Uses a simplified regex pattern for common email formats.
    """
    if not isinstance(email, str):
        return False
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url):
    """Check if a string is a valid HTTP/HTTPS URL."""
    if not isinstance(url, str):
        return False
    pattern = r"^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip):
    """Check if a string is a valid IPv4 address."""
    if not isinstance(ip, str):
        return False
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
            if part != str(num):
                return False
        except ValueError:
            return False
    return True


def is_strong_password(password):
    """Check if a password meets strength requirements.

    Requirements:
    - At least 8 characters
    - Contains uppercase letter
    - Contains lowercase letter
    - Contains digit
    - Contains special character
    """
    if not isinstance(password, str):
        return False
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_phone(phone):
    """Check if a string is a valid phone number.

    Supports formats: (123) 456-7890, 123-456-7890, 1234567890, +1-123-456-7890
    """
    if not isinstance(phone, str):
        return False
    pattern = r"^(\+\d{1,3}-?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$"
    return bool(re.match(pattern, phone))
