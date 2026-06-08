from typing import TYPE_CHECKING

from sqlalchemy import (
    Boolean,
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
    from app.modules.students.models import Student
    from app.modules.parents.models import Parent


class StudentParent(Base, BaseModelMixin):
    __tablename__ = "student_parents"

    student_id: Mapped[UUID] = mapped_column(
        ForeignKey("students.id"),
        nullable=False
    )

    parent_id: Mapped[UUID] = mapped_column(
        ForeignKey("parents.id"),
        nullable=False
    )

    relationship_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    is_primary_contact: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    student: Mapped["Student"] = relationship(
        "Student",
        back_populates="student_parents"
    )

    parent: Mapped["Parent"] = relationship(
        "Parent",
        back_populates="student_parents"
    )