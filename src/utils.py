"""Generic utils for the project."""

import bcrypt

from secrets import master_password


def encrypt_password(password: str) -> str:
    """Encrypt passwords before writing to DB."""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(f"{password}{master_password}".encode(), salt)


def check_pass(password_input: str, password_encrypted: bytes) -> bool:
    """Check the password matches what's stored in the DB."""
    return bcrypt.checkpw(f"{password_input}{master_password}".encode(), password_encrypted)
