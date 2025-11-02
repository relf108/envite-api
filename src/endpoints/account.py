"""Endpoints pertaining to an account."""

from fastapi import APIRouter

router = APIRouter(prefix="/account")


@router.get("")
async def get_account() -> dict:
    """Get account endpoints information."""
    return {"endpoints": "account"}
