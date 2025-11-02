"""Unit tests for utils module."""

from src.utils import check_pass, encrypt_password


def test_encrypt_password() -> None:
    """Test that encrypt_password returns a valid bcrypt hash."""
    password = "test_password_123"

    encrypted = encrypt_password(password)

    assert encrypted is not None
    assert isinstance(encrypted, bytes)
    assert encrypted.startswith(b"$2b$")
    assert len(encrypted) == 60


def test_encrypt_password_different_hashes() -> None:
    """Test that encrypt_password generates different hashes for same password."""
    password = "same_password"

    hash1 = encrypt_password(password)
    hash2 = encrypt_password(password)

    assert hash1 != hash2


def test_encrypt_password_empty_string() -> None:
    """Test that encrypt_password handles empty string."""
    encrypted = encrypt_password("")

    assert encrypted is not None
    assert isinstance(encrypted, bytes)
    assert encrypted.startswith(b"$2b$")


def test_can_check_pass() -> None:
    """Test that passwords always encrypt the same way."""

    pass_1 = encrypt_password("test")
    assert check_pass("test", pass_1)
