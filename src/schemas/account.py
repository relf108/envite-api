"""Pydantic Schemas for accounts."""

from pydantic import BaseModel, Secret


class Account(BaseModel):
    """Response Model for an `Account`."""

    id: str
    password: Secret[str]
    name: str
