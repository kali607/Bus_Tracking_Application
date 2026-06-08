from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict
)


class ParentCreate(BaseModel):
    user_id: UUID
    home_address: str


class ParentUpdate(BaseModel):
    home_address: str | None = None


class ParentResponse(BaseModel):
    id: UUID
    user_id: UUID
    home_address: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )