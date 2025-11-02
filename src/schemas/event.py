"""Pydantic Schemas for events."""

import uuid

from pydantic import BaseModel, Secret

from src.models.event import Event as DbEvent
from src.schemas.account import Account
from utils import encrypt_password


class Location(BaseModel):
    """Model for a `Location`."""

    id: str
    lat: str
    long: str


class LocationCreate(BaseModel):
    """Request model for creating a `Location`."""

    lat: str
    long: str


class EventCreate(BaseModel):
    """Request model for creating an `Event`."""

    event_password: str | None = None
    organiser_password: str
    title: str
    description: str
    location: LocationCreate
    organiser_ids: list[str] = []
    invited_ids: list[str] = []

    def creation_data(self, location_id: str) -> DbEvent:
        """Return an object ready for insertion into the DB."""

        event_id = str(uuid.uuid4())
        return DbEvent(
            id=event_id,
            event_password=encrypt_password(self.event_password),
            organiser_password=encrypt_password(self.organiser_password),
            title=self.title,
            description=self.description,
            location_id=location_id,
        )


class Event(BaseModel):
    """Model for an `Event`."""

    id: str
    event_password: Secret[str] | None
    organiser_password: Secret[str]
    organisers: list[Account]
    invited: list[Account]
    attending: list[Account]
    not_attending: list[Account]
    title: str
    description: str
    location: Secret[Location]

    @property
    def is_private(self) -> bool:
        """Is the `Event` private."""
        return bool(self.event_password)
