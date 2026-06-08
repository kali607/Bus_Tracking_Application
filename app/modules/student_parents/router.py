from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    status
)

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.dependencies import get_current_user

from .schemas import (
    StudentParentCreate,
    StudentParentUpdate,
    StudentParentResponse
)

from .service import (
    student_parent_service
)

router = APIRouter(
    prefix="/student-parents",
    tags=["Student Parents"]
)


@router.post(
    "",
    response_model=StudentParentResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_student_parent(
    request: StudentParentCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_parent_service.create_student_parent(
        db,
        request
    )


@router.get(
    "",
    response_model=list[StudentParentResponse]
)
async def get_student_parents(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_parent_service.get_student_parents(
        db
    )


@router.get(
    "/{student_parent_id}",
    response_model=StudentParentResponse
)
async def get_student_parent(
    student_parent_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_parent_service.get_student_parent(
        db,
        student_parent_id
    )


@router.patch(
    "/{student_parent_id}",
    response_model=StudentParentResponse
)
async def update_student_parent(
    student_parent_id: UUID,
    request: StudentParentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_parent_service.update_student_parent(
        db,
        student_parent_id,
        request
    )


@router.delete(
    "/{student_parent_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_student_parent(
    student_parent_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    await student_parent_service.delete_student_parent(
        db,
        student_parent_id
    )