"""
Dependencies for route protection and user authentication.
"""
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from core.database import get_db
from auth.models import User
from auth.security import decode_access_token

# Define standard HTTPBearer security scheme
security = HTTPBearer(auto_error=True)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """
    Dependency to get the currently authenticated user from the JWT bearer token.

    Steps:
      1. Parse JWT bearer credentials from Authorization header
      2. Decode and validate JWT signatures and expiration
      3. Extract user subject ('sub' which holds user email)
      4. Retrieve complete User details from PostgreSQL database
    """
    token = credentials.credentials
    payload = decode_access_token(token)

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials or token has expired",
        headers={"WWW-Authenticate": "Bearer"},
    )

    if not payload:
        raise credentials_exception

    email = payload.get("sub")
    if not email:
        raise credentials_exception

    # Query the user from the database
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise credentials_exception

    return user
