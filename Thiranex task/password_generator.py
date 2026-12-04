
import string
import secrets


def generate_password(length=16):

    if length < 12:
        raise ValueError(
            "Password length must be at least 12."
        )

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    symbols = "!@#$%^&*()-_=+"

    all_characters = (
        lowercase + uppercase + numbers + symbols
    )

    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(numbers),
        secrets.choice(symbols)
    ]

    for _ in range(length - 4):
        password.append(
            secrets.choice(all_characters)
        )

    secrets.SystemRandom().shuffle(password)

    return "".join(password)
