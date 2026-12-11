# Password hashing helpers. Plaintext passwords are never stored.
import bcrypt

# Used when an email is unknown so both paths cost the same amount of time.
_DUMMY_HASH = bcrypt.hashpw(b"not-a-real-password", bcrypt.gensalt())


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, password_hash: str | None) -> bool:
    try:
        stored = password_hash.encode("utf-8") if password_hash else _DUMMY_HASH
        return bcrypt.checkpw(password.encode("utf-8"), stored)
    except (ValueError, TypeError):
        return False
