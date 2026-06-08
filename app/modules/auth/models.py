import uuid

from datetime import datetime, UTC

from sqlalchemy import (
    ForeignKey,
    String,
    Boolean,
    DateTime
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column
)

from app.core.database import Base


class OTPVerification(Base):

    __tablename__ = "otp_verifications"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id")
    )

    otp_hash: Mapped[str] = mapped_column(
        String
    )

    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )

    is_used: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(UTC)
    )