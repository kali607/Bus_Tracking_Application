from sqlalchemy import String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column,relationship

from app.core.database import Base
from app.shared.mixins import TimestampMixin,BaseModelMixin
class School(Base, BaseModelMixin):
    __tablename__ = "schools"

    school_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    main_office_address: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    branches = relationship(
    "Branch",
    back_populates="school"
)