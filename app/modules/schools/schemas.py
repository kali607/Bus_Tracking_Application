from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class SchoolCreate(BaseModel):
    school_name: str
    main_office_address: str


class SchoolUpdate(BaseModel):
    school_name: str | None = None
    main_office_address: str | None = None


class SchoolResponse(BaseModel):
    id: UUID
    school_name: str
    main_office_address: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )