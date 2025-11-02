"""Endpoints pertaining to an event."""

from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.crud.event import create_event as create_event_db
from src.database import get_db
from src.schemas.event import Event, EventCreate

router = APIRouter(prefix="/event")


@router.get("")
async def get_event() -> Event:
    """Get event endpoints information."""
    return {"endpoints": "event"}


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_event(
    event_data: EventCreate,
    db: Annotated[Session, Depends(get_db)],
) -> dict:
    """Create a new event."""
    return create_event_db(event_data, db)
