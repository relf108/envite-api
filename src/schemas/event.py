"""Pydantic Schemas for events."""

import uuid

from pydantic import BaseModel, Secret

from src.models.event import Event as DbEvent
from src.schemas.account import Account
from src.utils import encrypt_password


class Location(BaseModel):
    """Model for a `Location`."""

    id: str
    lat: str
    long: str

    @classmethod
    def from_db(cls, db_location) -> "Location":
        """Create a Location model from a DB Location."""
        return cls(
            id=db_location.id,
            lat=db_location.lat,
            long=db_location.long,
        )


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
    organiser_ids: list[str]
    invited_ids: list[str] = []

    def creation_data(self, location_id: str) -> DbEvent:
        """Return an object ready for insertion into the DB."""

        event_id = str(uuid.uuid4())
        event_password = (
            encrypt_password(self.event_password) if self.event_password else None
        )
        return DbEvent(
            id=event_id,
            event_password=event_password,
            organiser_password=encrypt_password(self.organiser_password),
            title=self.title,
            description=self.description,
            location_id=location_id,
        )


class EventGet(BaseModel):
    """Request model for creating an event."""

    id: str
    event_password: Secret[str] | None


class Event(BaseModel):
    """Model for an `Event`."""

    id: str
    event_password: Secret[str] | None
    organiser_password: Secret[str]
    organisers: list[Account]
    invited: list[Account | None]
    attending: list[Account | None]
    not_attending: list[Account | None]
    title: str
    description: str
    location: Location

    @property
    def is_private(self) -> bool:
        """Is the `Event` private."""
        return bool(self.event_password)

    @classmethod
    def from_db(cls, db_event: DbEvent) -> "Event":
        """Create an `Event` model from a DB Event."""
        return cls(
            id=db_event.id,
            event_password=db_event.event_password,
            organiser_password=db_event.organiser_password,
            organisers=[Account.from_db(x) for x in db_event.organisers],
            invited=[Account.from_db(x) for x in db_event.invited_accounts],
            attending=[Account.from_db(x) for x in db_event.attending_accounts],
            not_attending=[Account.from_db(x) for x in db_event.not_attending_accounts],
            title=db_event.title,
            description=db_event.description,
            location=Location.from_db(db_event.location),
        )
