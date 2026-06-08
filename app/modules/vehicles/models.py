from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    Integer,
    String,
    UniqueConstraint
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
    from app.modules.branches.models import Branch

if TYPE_CHECKING:
    from app.modules.trips.models import Trip

if TYPE_CHECKING:
    from app.modules.tracking_logs.models import TrackingLog

class Vehicle(Base, BaseModelMixin):
    __tablename__ = "vehicles"

    __table_args__ = (
        UniqueConstraint(
            "license_plate_no",
            name="uq_vehicle_license_plate"
        ),
        UniqueConstraint(
            "chassis_number",
            name="uq_vehicle_chassis_number"
        ),
    )

    branch_id: Mapped[UUID] = mapped_column(
        ForeignKey("branches.id"),
        nullable=False
    )

    license_plate_no: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    chassis_number: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    seating_capacity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    branch: Mapped["Branch"] = relationship(
        "Branch",
        back_populates="vehicles"
    )

    trips: Mapped[list["Trip"]] = relationship(
    "Trip",
    back_populates="vehicle"
    )

    tracking_logs: Mapped[list["TrackingLog"]] = relationship(
    "TrackingLog",
    back_populates="vehicle"
    )