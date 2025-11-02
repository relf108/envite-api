"""Location model."""

from typing import ClassVar

from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from .base import Base


class Location(Base):
    """Location database model."""

    __tablename__ = "locations"
    __table_args__: ClassVar[dict] = {"schema": "envite"}

    id = Column(String, primary_key=True)
    lat = Column(String, nullable=False)
    long = Column(String, nullable=False)

    events = relationship("Event", back_populates="location")
