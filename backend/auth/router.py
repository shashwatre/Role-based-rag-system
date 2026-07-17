"""
Router for Authentication, User sessions, and Roles module.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from core.config import ROLES
from core.database import get_db
from auth.models import User
from auth.schemas import RoleOut, UserRegister, UserLogin, Token, UserOut
from auth.security import hash_password, verify_password, create_access_token
from auth.dependencies import get_current_user

router = APIRouter(tags=["auth"])


# ── Available Roles (Public) ─────────────────────────────────────

@router.get("/api/roles", response_model=list[RoleOut])
async def get_roles():
    """
    Return all available roles a user can select.
    """
    return ROLES


# ── Authentication Routes ──────────────────────────────────────────

@router.post(
    "/api/auth/register", 
    response_model=UserOut, 
    status_code=status.HTTP_201_CREATED
)
async def register(payload: UserRegister, db: Session = Depends(get_db)):
    """
    Register a new internal user account.
    Stores name, email, hashed password, and default role in PostgreSQL.
    """
    # Check if role is valid
    valid_role_ids = [role["id"] for role in ROLES]
    if payload.role not in valid_role_ids:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid role. Must be one of: {', '.join(valid_role_ids)}"
        )

    # Check if email already exists
    existing_user = db.query(User).filter(User.email == payload.email.strip().lower()).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user with this email address is already registered."
        )

    # Hash the user's password
    hashed_pwd = hash_password(payload.password)

    # Save user to PostgreSQL
    new_user = User(
        name=payload.name.strip(),
        email=payload.email.strip().lower(),
        hashed_password=hashed_pwd,
        role=payload.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post("/api/auth/login", response_model=Token)
async def login(payload: UserLogin, db: Session = Depends(get_db)):
    """
    Authenticate user credentials.
    Generates a secure, short-lived JWT token containing minimal claims.
    """
    email_clean = payload.email.strip().lower()
    
    # Query user details
    user = db.query(User).filter(User.email == email_clean).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )

    # Create access token with minimal claims (sub, role, exp)
    token = create_access_token(subject=user.email, role=user.role)

    return Token(access_token=token)


@router.get("/api/auth/me", response_model=UserOut)
async def get_me(current_user: User = Depends(get_current_user)):
    """
    Get authenticated user profile details from database.
    Securely restricted using standard JWT bearer verification.
    """
    return current_user
