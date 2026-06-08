from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field
)


class VehicleCreate(BaseModel):
    branch_id: UUID
    license_plate_no: str
    chassis_number: str
    seating_capacity: int = Field(
        gt=0
    )


class VehicleUpdate(BaseModel):
    license_plate_no: str | None = None
    chassis_number: str | None = None
    seating_capacity: int | None = Field(
        default=None,
        gt=0
    )


class VehicleResponse(BaseModel):
    id: UUID
    branch_id: UUID
    license_plate_no: str
    chassis_number: str
    seating_capacity: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )