"""Endpoints pertaining to an account."""

from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.crud.account import create_account as create_account_db
from src.database import get_db
from src.schemas.account import Account as AccountSchema, AccountCreate

router = APIRouter(prefix="/account")


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_account(
    account: AccountCreate,
    db: Annotated[Session, Depends(get_db)],
) -> AccountSchema:
    """Create new account endpoint."""
    return create_account_db(account, db)


@router.get("")
async def get_account() -> dict:
    """Get account endpoints information."""
    return {"endpoints": "account"}
