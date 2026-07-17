"""
Security utilities including password hashing and JWT lifecycle management.
"""
import os
from datetime import datetime, timedelta
import bcrypt
from jose import jwt, JWTError

# ── JWT Settings ──────────────────────────────────────────────────
# Load settings from environment, fallback to a secure key if missing
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
if not JWT_SECRET_KEY:
    raise ValueError("JWT_SECRET_KEY environment variable is not configured in .env")

JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 120  # Token valid for 2 hours


# ── Password Hashing (Bcrypt) ──────────────────────────────────────

def hash_password(password: str) -> str:
    """
    Generate a secure bcrypt hash of a plain text password.
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain text password against a stored bcrypt hash.
    """
    try:
        return bcrypt.checkpw(
            plain_password.encode("utf-8"), 
            hashed_password.encode("utf-8")
        )
    except Exception:
        return False


# ── JWT Utilities (python-jose) ───────────────────────────────────

def create_access_token(subject: str, role: str, expires_delta: timedelta = None) -> str:
    """
    Generate a signed JWT access token.
    Contains only minimal claims: sub (user identifier/email), role, exp.
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode = {
        "sub": subject,
        "role": role,
        "exp": expire
    }
    
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> dict:
    """
    Decode and validate a JWT access token.
    Returns the decoded claims payload, or None if the token is invalid/expired.
    """
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        return payload
    except JWTError:
        return None
