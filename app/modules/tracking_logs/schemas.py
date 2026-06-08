from uuid import UUID

from pydantic import BaseModel

from datetime import datetime


class TrackingLogCreate(BaseModel):

    trip_id: UUID

    current_latitude: float

    current_longitude: float


class TrackingLogResponse(
    BaseModel
):

    id: UUID

    trip_id: UUID

    vehicle_id: UUID

    current_latitude: float

    current_longitude: float

    pinged_at: datetime

    created_at: datetime

    updated_at: datetime

    model_config = {
        "from_attributes": True
    }