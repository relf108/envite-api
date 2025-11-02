"""Pydantic Schemas for events."""

from pydantic import BaseModel, Secret

from src.schemas.account import Account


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
