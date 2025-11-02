"""Event model."""

from typing import ClassVar

from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.orm import relationship

from src.models.base import Base


class Event(Base):
    """Event database model."""

    __tablename__ = "events"
    __table_args__: ClassVar[dict] = {"schema": "envite"}

    id = Column(String, primary_key=True)
    event_password = Column(String, nullable=True)
    organiser_password = Column(String, nullable=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    location_id = Column(String, ForeignKey("envite.locations.id"), nullable=False)

    location = relationship("Location", back_populates="events")
    organisers = relationship(
        "Account",
        secondary="envite.event_organisers",
        back_populates="organised_events",
    )
    invited_accounts = relationship(
        "Account",
        secondary="envite.event_invited",
        back_populates="invited_events",
    )
    attending_accounts = relationship(
        "Account",
        secondary="envite.event_attending",
        back_populates="attending_events",
    )
    not_attending_accounts = relationship(
        "Account",
        secondary="envite.event_not_attending",
        back_populates="not_attending_events",
    )
