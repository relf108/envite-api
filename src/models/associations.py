"""Association tables for event relationships."""

from typing import ClassVar

from sqlalchemy import Column, String, ForeignKey

from .base import Base


class EventOrganiser(Base):
    """Event organiser association table."""

    __tablename__ = "event_organisers"
    __table_args__: ClassVar[dict] = {"schema": "envite"}

    event_id = Column(String, ForeignKey("envite.events.id", ondelete="CASCADE"), primary_key=True)
    account_id = Column(String, ForeignKey("envite.accounts.id", ondelete="CASCADE"), primary_key=True)


class EventInvited(Base):
    """Event invited association table."""

    __tablename__ = "event_invited"
    __table_args__: ClassVar[dict] = {"schema": "envite"}

    event_id = Column(String, ForeignKey("envite.events.id", ondelete="CASCADE"), primary_key=True)
    account_id = Column(String, ForeignKey("envite.accounts.id", ondelete="CASCADE"), primary_key=True)


class EventAttending(Base):
    """Event attending association table."""

    __tablename__ = "event_attending"
    __table_args__: ClassVar[dict] = {"schema": "envite"}

    event_id = Column(String, ForeignKey("envite.events.id", ondelete="CASCADE"), primary_key=True)
    account_id = Column(String, ForeignKey("envite.accounts.id", ondelete="CASCADE"), primary_key=True)


class EventNotAttending(Base):
    """Event not attending association table."""

    __tablename__ = "event_not_attending"
    __table_args__: ClassVar[dict] = {"schema": "envite"}

    event_id = Column(String, ForeignKey("envite.events.id", ondelete="CASCADE"), primary_key=True)
    account_id = Column(String, ForeignKey("envite.accounts.id", ondelete="CASCADE"), primary_key=True)
