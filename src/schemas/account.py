"""Pydantic Schemas for accounts."""

from uuid import uuid4

from pydantic import BaseModel, Secret

from src.models.account import Account as DbAccount
from src.utils import encrypt_password


class AccountCreate(BaseModel):
    """Request model for creating an account."""

    name: str
    password: str

    def creation_data(self) -> DbAccount:
        """Return an object ready for insertion into the DB."""

        account_id = str(uuid4())
        encrypted_password = encrypt_password(self.password)
        return DbAccount(
            id=account_id,
            password=encrypted_password,
            name=self.name,
        )


class Account(BaseModel):
    """Response Model for an `Account`."""

    id: str
    password: Secret[str]
    name: str

    @classmethod
    def from_db(cls, db_account: DbAccount) -> "Account":
        """Create an Account model from a DB Account."""
        return cls(
            id=db_account.id,
            password=db_account.password,
            name=db_account.name,
        )
