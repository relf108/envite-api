"""Endpoints pertaining to an event."""

from typing import Annotated

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from src.crud.event import create_event as create_event_db
from src.crud.event import get_event as get_event_db
from src.database import get_db
from src.schemas.event import Event, EventCreate, EventGet

router = APIRouter(prefix="/event")


@router.get("/{event_id}")
async def get_event(
    event: EventGet,
    db: Annotated[Session, Depends(get_db)],
) -> Event:
    """Get event endpoints information."""
    return get_event_db(event, db)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_event(
    event_data: EventCreate,
    db: Annotated[Session, Depends(get_db)],
) -> dict:
    """Create a new event."""
    return create_event_db(event_data, db)
