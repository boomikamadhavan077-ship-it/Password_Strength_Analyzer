
import re
import string

from common_passwords import COMMON_PASSWORDS


def check_password(password):

    suggestions = []
    checks = []

    if len(password) >= 12:
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Use at least 12 characters."
        )

    if any(char.isupper() for char in password):
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Add at least one uppercase letter."
        )

    if any(char.islower() for char in password):
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Add at least one lowercase letter."
        )

    if any(char.isdigit() for char in password):
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Include at least one number."
        )

    if any(char in string.punctuation for char in password):
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Include a special character such as @, # or !."
        )

    if password.lower() not in COMMON_PASSWORDS:
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Avoid commonly used passwords."
        )

    if not re.search(r"(.)\1{2,}", password):
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Avoid repeating the same character."
        )

    if not re.search(
        r"(0123|1234|2345|3456|4567|5678|6789|abcd|qwerty)",
        password.lower()
    ):
        checks.append(True)
    else:
        checks.append(False)
        suggestions.append(
            "Avoid predictable character sequences."
        )

    score = sum(checks)

    if password.lower() in COMMON_PASSWORDS or len(password) < 8:
        strength = "Very Weak"

    elif score <= 3:
        strength = "Weak"

    elif score <= 5:
        strength = "Moderate"

    elif score <= 7:
        strength = "Strong"

    else:
        strength = "Very Strong"

    if not suggestions:
        suggestions.append(
            "Your password meets all the basic checks."
        )

    return {
        "score": score,
        "strength": strength,
        "checks": checks,
        "suggestions": suggestions
    }
