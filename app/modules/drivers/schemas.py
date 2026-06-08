from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict
)


class DriverCreate(BaseModel):
    user_id: UUID
    commercial_license_no: str


class DriverUpdate(BaseModel):
    commercial_license_no: str | None = None


class DriverResponse(BaseModel):
    id: UUID
    user_id: UUID
    commercial_license_no: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )