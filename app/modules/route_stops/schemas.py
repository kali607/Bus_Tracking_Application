from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    Field
)


class RouteStopCreate(BaseModel):
    route_id: UUID
    stop_name: str
    stop_latitude: float
    stop_longitude: float
    stop_sequence_order: int = Field(
        gt=0
    )


class RouteStopUpdate(BaseModel):
    stop_name: str | None = None
    stop_latitude: float | None = None
    stop_longitude: float | None = None
    stop_sequence_order: int | None = Field(
        default=None,
        gt=0
    )


class RouteStopResponse(BaseModel):
    id: UUID
    route_id: UUID
    stop_name: str
    stop_latitude: float
    stop_longitude: float
    stop_sequence_order: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )