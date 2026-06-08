import uuid

from sqlalchemy import (
    String,
    Boolean,
    DateTime
)

from sqlalchemy.orm import Mapped, mapped_column,relationship

from datetime import datetime, UTC

from app.core.database import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.modules.drivers.models import Driver

if TYPE_CHECKING:
    from app.modules.parents.models import Parent

class User(Base):

    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4
    )

    first_name: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )

    last_name: Mapped[str | None] = mapped_column(
        String,
        nullable=True
    )

    mobile_number: Mapped[str] = mapped_column(
        String,
        unique=True,
        index=True
    )

    is_mobile_verified: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC)
    )

    driver: Mapped["Driver"] = relationship(
    "Driver",
    back_populates="user",
    uselist=False
    )

    parent: Mapped["Parent"] = relationship(
    "Parent",
    back_populates="user",
    uselist=False
    )