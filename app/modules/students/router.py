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
    StudentCreate,
    StudentUpdate,
    StudentResponse
)

from .service import (
    student_service
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.post(
    "",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_student(
    request: StudentCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_service.create_student(
        db,
        request
    )


@router.get(
    "",
    response_model=list[StudentResponse]
)
async def get_students(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_service.get_students(
        db
    )


@router.get(
    "/{student_id}",
    response_model=StudentResponse
)
async def get_student(
    student_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_service.get_student(
        db,
        student_id
    )


@router.patch(
    "/{student_id}",
    response_model=StudentResponse
)
async def update_student(
    student_id: UUID,
    request: StudentUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await student_service.update_student(
        db,
        student_id,
        request
    )


@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_student(
    student_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    await student_service.delete_student(
        db,
        student_id
    )