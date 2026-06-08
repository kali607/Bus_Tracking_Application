from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    DateTime,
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
    from app.modules.drivers.models import Driver
    from app.modules.vehicles.models import Vehicle
    from app.modules.routes.models import Route

if TYPE_CHECKING:
    from app.modules.tracking_logs.models import TrackingLog
class Trip(Base, BaseModelMixin):
    __tablename__ = "trips"

    route_id: Mapped[UUID] = mapped_column(
        ForeignKey("routes.id"),
        nullable=False
    )

    vehicle_id: Mapped[UUID] = mapped_column(
        ForeignKey("vehicles.id"),
        nullable=False
    )

    driver_id: Mapped[UUID] = mapped_column(
        ForeignKey("drivers.id"),
        nullable=False
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    ended_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    trip_status: Mapped[str] = mapped_column(
        String(30),
        default="NOT_STARTED"
    )

    route: Mapped["Route"] = relationship(
        "Route",
        back_populates="trips"
    )

    vehicle: Mapped["Vehicle"] = relationship(
        "Vehicle",
        back_populates="trips"
    )

    driver: Mapped["Driver"] = relationship(
        "Driver",
        back_populates="trips"
    )

    tracking_logs: Mapped[list["TrackingLog"]] = relationship(
    "TrackingLog",
    back_populates="trip"
    )