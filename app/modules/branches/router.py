from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    status
)
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import (
    get_current_user
)

from .schemas import (
    BranchCreate,
    BranchUpdate,
    BranchResponse
)

from .service import (
    branch_service
)

router = APIRouter(prefix="/branches",
    tags=["Branches"])


@router.post(
    "",
    response_model=BranchResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_branch(
    request: BranchCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await branch_service.create_branch(
        db,
        request
    )


@router.get(
    "",
    response_model=list[BranchResponse]
)
async def get_branches(
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await branch_service.get_branches(
        db
    )


@router.get(
    "/{branch_id}",
    response_model=BranchResponse
)
async def get_branch(
    branch_id: UUID,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await branch_service.get_branch(
        db,
        branch_id
    )


@router.patch(
    "/{branch_id}",
    response_model=BranchResponse
)
async def update_branch(
    branch_id: UUID,
    request: BranchUpdate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await branch_service.update_branch(
        db,
        branch_id,
        request
    )


@router.delete(
    "/{branch_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_branch(
    branch_id: UUID,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    await branch_service.delete_branch(
        db,
        branch_id
    )