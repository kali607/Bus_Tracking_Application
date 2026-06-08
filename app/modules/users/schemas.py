from uuid import UUID

from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field
)


class UserResponse(BaseModel):

    id: UUID

    first_name: str | None

    last_name: str | None

    mobile_number: str

    is_mobile_verified: bool

    is_active: bool

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


class UpdateProfileRequest(BaseModel):

    first_name: str = Field(
        min_length=2,
        max_length=50
    )

    last_name: str = Field(
        min_length=2,
        max_length=50
    )