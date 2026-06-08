from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    String
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.core.database import Base
from app.shared.mixins import BaseModelMixin

if TYPE_CHECKING:
    from app.modules.users.models import User

if TYPE_CHECKING:
    from app.modules.trips.models import Trip
    
class Driver(Base, BaseModelMixin):
    __tablename__ = "drivers"

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    commercial_license_no: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="driver"
    )

    trips: Mapped[list["Trip"]] = relationship(
    "Trip",
    back_populates="driver"
    )