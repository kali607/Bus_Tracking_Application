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
    from app.modules.branches.models import Branch

if TYPE_CHECKING:
    from app.modules.route_stops.models import RouteStop

if TYPE_CHECKING:
    from app.modules.trips.models import Trip

class Route(Base, BaseModelMixin):
    __tablename__ = "routes"

    branch_id: Mapped[UUID] = mapped_column(
        ForeignKey("branches.id"),
        nullable=False
    )

    route_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    start_location_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    end_location_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    branch: Mapped["Branch"] = relationship(
        "Branch",
        back_populates="routes"
    )

    route_stops: Mapped[list["RouteStop"]] = relationship(
    "RouteStop",
    back_populates="route"
    )

    trips: Mapped[list["Trip"]] = relationship(
    "Trip",
    back_populates="route"
    )