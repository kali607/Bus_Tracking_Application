from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict
)


class TripCreate(BaseModel):
    route_id: UUID
    vehicle_id: UUID
    driver_id: UUID





class TripResponse(BaseModel):
    id: UUID
    route_id: UUID
    vehicle_id: UUID
    driver_id: UUID

    started_at: datetime | None
    ended_at: datetime | None

    trip_status: str

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )