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
    from app.modules.student_parents.models import StudentParent

class Student(Base, BaseModelMixin):
    __tablename__ = "students"

    branch_id: Mapped[UUID] = mapped_column(
        ForeignKey("branches.id"),
        nullable=False
    )

    admission_number: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    grade_level: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    rfid_card_number: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        nullable=False
    )

    branch: Mapped["Branch"] = relationship(
        "Branch",
        back_populates="students"
    )

    student_parents: Mapped[list["StudentParent"]] = relationship(
    "StudentParent",
    back_populates="student"
    )