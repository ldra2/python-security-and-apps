"""Module for validating passwords according to NIST SP 800-63B guidelines."""
import re


def validate_nist_password(password, common_passwords):
    """Validates password length, character classes, and blocklist presence."""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."

    if password.lower() in common_passwords:
        return False, "This password is too common. Please select a different secret."

    if (not re.search(r"[A-Z]", password) or
            not re.search(r"[a-z]", password) or
            not re.search(r"[0-9]", password)):
        return False, "Password must include uppercase, lowercase, and numbers."

    return True, "Password meets all security criteria."
