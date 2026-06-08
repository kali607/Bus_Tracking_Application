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
    ParentCreate,
    ParentUpdate,
    ParentResponse
)

from .service import (
    parent_service
)

router = APIRouter(
    prefix="/parents",
    tags=["Parents"]
)


@router.post(
    "",
    response_model=ParentResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_parent(
    request: ParentCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await parent_service.create_parent(
        db,
        request
    )


@router.get(
    "",
    response_model=list[ParentResponse]
)
async def get_parents(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await parent_service.get_parents(
        db
    )


@router.get(
    "/{parent_id}",
    response_model=ParentResponse
)
async def get_parent(
    parent_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await parent_service.get_parent(
        db,
        parent_id
    )


@router.patch(
    "/{parent_id}",
    response_model=ParentResponse
)
async def update_parent(
    parent_id: UUID,
    request: ParentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await parent_service.update_parent(
        db,
        parent_id,
        request
    )


@router.delete(
    "/{parent_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_parent(
    parent_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    await parent_service.delete_parent(
        db,
        parent_id
    )