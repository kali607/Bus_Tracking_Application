from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict
)


class StudentCreate(BaseModel):
    branch_id: UUID
    admission_number: str
    first_name: str
    last_name: str
    grade_level: str
    rfid_card_number: str


class StudentUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    grade_level: str | None = None
    rfid_card_number: str | None = None


class StudentResponse(BaseModel):
    id: UUID
    branch_id: UUID
    admission_number: str
    first_name: str
    last_name: str
    grade_level: str
    rfid_card_number: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )