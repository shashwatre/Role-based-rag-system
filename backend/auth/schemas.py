"""
Pydantic schemas for the authentication, user, and roles module.
"""
from pydantic import BaseModel, Field


class RoleOut(BaseModel):
    """Schema returned by GET /api/roles."""
    id: str
    label: str
    icon: str


class UserRegister(BaseModel):
    """Schema for incoming user registration request."""
    name: str = Field(..., min_length=2, max_length=100, examples=["John Doe"])
    email: str = Field(..., examples=["john.doe@company.com"])
    password: str = Field(..., min_length=6, max_length=100, examples=["secret123"])
    role: str = Field(..., examples=["backend_dev"])


class UserLogin(BaseModel):
    """Schema for incoming user login request."""
    email: str = Field(..., examples=["john.doe@company.com"])
    password: str = Field(..., examples=["secret123"])


class Token(BaseModel):
    """Schema returned upon successful authentication (JWT)."""
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    """Schema for user profile details (returned by /api/auth/me)."""
    id: int
    name: str
    email: str
    role: str

    class Config:
        from_attributes = True
