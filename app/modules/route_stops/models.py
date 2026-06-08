from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    Float,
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
    from app.modules.routes.models import Route


class RouteStop(Base, BaseModelMixin):
    __tablename__ = "route_stops"

    __table_args__ = (
        UniqueConstraint(
            "route_id",
            "stop_sequence_order",
            name="uq_route_stop_sequence"
        ),
    )

    route_id: Mapped[UUID] = mapped_column(
        ForeignKey("routes.id"),
        nullable=False
    )

    stop_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    stop_latitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    stop_longitude: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    stop_sequence_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    route: Mapped["Route"] = relationship(
        "Route",
        back_populates="route_stops"
    )