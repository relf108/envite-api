"""CRUD methods pertaining to an event."""

import uuid

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.database import get_db
from src.models.account import Account as AccountModel
from src.models.associations import EventInvited, EventOrganiser
from src.models.event import Event as EventModel
from src.models.location import Location as LocationModel
from src.schemas.event import EventCreate


def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
) -> dict:
    """Create a new event with location and associations."""
    # Create location
    location_id = str(uuid.uuid4())
    location = LocationModel(id=location_id, lat=event_data.location.lat, long=event_data.location.long)
    db.add(location)

    # Create event
    event_id = str(uuid.uuid4())
    event = EventModel(
        id=event_id,
        event_password=event_data.event_password,
        organiser_password=event_data.organiser_password,
        title=event_data.title,
        description=event_data.description,
        location_id=location_id,
    )
    db.add(event)

    # Add organisers
    for organiser_id in event_data.organiser_ids:
        account = db.query(AccountModel).filter(AccountModel.id == organiser_id).first()
        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Account {organiser_id} not found")
        organiser = EventOrganiser(event_id=event_id, account_id=organiser_id)
        db.add(organiser)

    # Add invited accounts
    for invited_id in event_data.invited_ids:
        account = db.query(AccountModel).filter(AccountModel.id == invited_id).first()
        if not account:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Account {invited_id} not found")
        invited = EventInvited(event_id=event_id, account_id=invited_id)
        db.add(invited)

    db.commit()
    db.refresh(event)

    return {"id": event_id, "message": "Event created successfully"}
