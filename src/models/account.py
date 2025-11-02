"""Account model."""

from typing import ClassVar

from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from .base import Base


class Account(Base):
    """Account database model."""

    __tablename__ = "accounts"
    __table_args__: ClassVar[dict] = {"schema": "envite"}

    id = Column(String, primary_key=True)
    password = Column(String, nullable=False)
    name = Column(String, nullable=False)

    organised_events = relationship(
        "Event",
        secondary="envite.event_organisers",
        back_populates="organisers",
    )
    invited_events = relationship(
        "Event",
        secondary="envite.event_invited",
        back_populates="invited_accounts",
    )
    attending_events = relationship(
        "Event",
        secondary="envite.event_attending",
        back_populates="attending_accounts",
    )
    not_attending_events = relationship(
        "Event",
        secondary="envite.event_not_attending",
        back_populates="not_attending_accounts",
    )
