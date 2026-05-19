"""
Pydantic schemas for the auth / roles module.
"""
from pydantic import BaseModel


class RoleOut(BaseModel):
    """Schema returned by GET /api/roles."""
    id: str
    label: str
    icon: str
