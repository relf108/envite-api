"""CRUD functions pertaining to account."""

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.database import get_db
from src.models.account import Account as AccountModel
from src.schemas.account import Account as AccountSchema, AccountCreate


def create_account(account: AccountCreate, db: Session = Depends(get_db())) -> AccountSchema:
    """Create a new account."""
    # Check if account with same name already exists
    existing_account = db.query(AccountModel).filter(AccountModel.name == account.name).first()
    if existing_account:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Account with this name already exists",
        )

    # Create new account
    new_account = account.creation_data()
    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return AccountSchema(
        id=new_account.id,
        password=new_account.password,
        name=new_account.name,
    )
