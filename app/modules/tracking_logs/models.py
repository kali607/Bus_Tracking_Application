from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey
)

from sqlalchemy.dialects.postgresql import UUID

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.core.database import Base
from app.shared.mixins import BaseModelMixin
from sqlalchemy.sql import func
if TYPE_CHECKING:
    from app.modules.trips.models import Trip
    from app.modules.vehicles.models import Vehicle


class TrackingLog(Base, BaseModelMixin):
    __tablename__ = "tracking_logs"

    trip_id: Mapped[UUID] = mapped_column(
        ForeignKey("trips.id"),
        nullable=False
    )

    vehicle_id: Mapped[UUID] = mapped_column(
        ForeignKey("vehicles.id"),
        nullable=False
    )

    current_latitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    current_longitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    pinged_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    trip: Mapped["Trip"] = relationship(
        "Trip",
        back_populates="tracking_logs"
    )

    vehicle: Mapped["Vehicle"] = relationship(
        "Vehicle",
        back_populates="tracking_logs"
    )