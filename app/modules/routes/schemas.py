from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict
)


class RouteCreate(BaseModel):
    branch_id: UUID
    route_name: str
    start_location_name: str
    end_location_name: str


class RouteUpdate(BaseModel):
    route_name: str | None = None
    start_location_name: str | None = None
    end_location_name: str | None = None


class RouteResponse(BaseModel):
    id: UUID
    branch_id: UUID
    route_name: str
    start_location_name: str
    end_location_name: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )