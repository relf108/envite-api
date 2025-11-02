"""CRUD methods pertaining to an event."""

import uuid

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from starlette.status import HTTP_401_UNAUTHORIZED

from src.database import get_db
from src.models.account import Account as AccountModel
from src.models.associations import EventInvited, EventOrganiser
from src.models.location import Location as LocationModel
from src.models.event import Event as EventModel
from src.schemas.event import EventCreate, Event, EventGet
from src.utils import check_pass


def create_event(
    event_data: EventCreate,
    db: Session = Depends(get_db),
) -> dict:
    """Create a new event with location and associations."""
    # Create location
    location_id = str(uuid.uuid4())
    location = LocationModel(
        id=location_id, lat=event_data.location.lat, long=event_data.location.long
    )
    db.add(location)

    # Create event
    event = event_data.creation_data(location_id)
    db.add(event)

    # Add organisers
    for organiser_id in event_data.organiser_ids:
        account = db.query(AccountModel).filter(AccountModel.id == organiser_id).first()
        if not account:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Account {organiser_id} not found",
            )
        organiser = EventOrganiser(event_id=event.id, account_id=organiser_id)
        db.add(organiser)

    # Add invited accounts
    for invited_id in event_data.invited_ids:
        account = db.query(AccountModel).filter(AccountModel.id == invited_id).first()
        if not account:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Account {invited_id} not found",
            )
        invited = EventInvited(event_id=event.id, account_id=invited_id)
        db.add(invited)

    db.commit()
    db.refresh(event)

    return {"id": event.id, "message": "Event created successfully"}


def get_event(
    event_request: EventGet,
    db: Session = Depends(get_db),
) -> Event:
    """Get an event"""

    db_event = db.query(EventModel).filter(EventModel.id == event_request.id).first()

    if not db_event:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Event {event_request.id} not found",
        )

    event = Event.from_db(db_event)

    ## if event is public just return it
    if not event.is_private:
        return event

    if not check_pass(
        event_request.event_password.get_secret_value(),
        event.event_password.get_secret_value(),
    ):
        raise HTTPException(
            status_code=HTTP_401_UNAUTHORIZED, detail="Incorrect password for event."
        )

    return event
