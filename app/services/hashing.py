import hashlib
import secrets

ITERATIONS = 600_000


def hash_password(password: str) -> str:
    """Hache un mot de passe avec PBKDF2-SHA256 et un sel aléatoire."""
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${digest.hex()}"
