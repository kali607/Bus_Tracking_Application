from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict
)


class StudentParentCreate(BaseModel):
    student_id: UUID
    parent_id: UUID
    relationship_type: str
    is_primary_contact: bool = False


class StudentParentUpdate(BaseModel):
    relationship_type: str | None = None
    is_primary_contact: bool | None = None


class StudentParentResponse(BaseModel):
    id: UUID
    student_id: UUID
    parent_id: UUID
    relationship_type: str
    is_primary_contact: bool
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )