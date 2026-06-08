from typing import TYPE_CHECKING

from sqlalchemy import (
    ForeignKey,
    Text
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
    from app.modules.student_parents.models import StudentParent

class Parent(Base, BaseModelMixin):
    __tablename__ = "parents"

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    home_address: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="parent"
    )

    student_parents: Mapped[list["StudentParent"]] = relationship(
    "StudentParent",
    back_populates="parent"
    )