"""
Auth / Roles router — provides the list of available roles.
"""
from fastapi import APIRouter
from core.config import ROLES
from auth.schemas import RoleOut

router = APIRouter(prefix="/api", tags=["roles"])


@router.get("/roles", response_model=list[RoleOut])
async def get_roles():
    """Return all available roles a user can select."""
    return ROLES
