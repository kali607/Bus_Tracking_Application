from uuid import UUID
from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict
)


class BranchCreate(BaseModel):
    school_id: UUID
    branch_name: str
    branch_address: str


class BranchUpdate(BaseModel):
    branch_name: str | None = None
    branch_address: str | None = None


class BranchResponse(BaseModel):
    id: UUID
    school_id: UUID
    branch_name: str
    branch_address: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )