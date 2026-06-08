from uuid import uuid4

from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.core.database import Base
from app.shared.mixins import BaseModelMixin

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.modules.students.models import Student

if TYPE_CHECKING:
    from app.modules.vehicles.models import Vehicle

if TYPE_CHECKING:
    from app.modules.routes.models import Route

class Branch(Base, BaseModelMixin):
    __tablename__ = "branches"

    school_id: Mapped[UUID] = mapped_column(
        ForeignKey("schools.id"),
        nullable=False
    )

    branch_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    branch_address: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    school: Mapped["School"] = relationship(
        "School",
        back_populates="branches"
    )

    students: Mapped[list["Student"]] = relationship(
    "Student",
    back_populates="branch"
    )

    vehicles: Mapped[list["Vehicle"]] = relationship(
    "Vehicle",
    back_populates="branch"
    )

    routes: Mapped[list["Route"]] = relationship(
    "Route",
    back_populates="branch"
    )