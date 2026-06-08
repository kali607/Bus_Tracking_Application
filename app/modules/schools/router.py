from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID

from app.core.database import get_db
from app.core.dependencies import get_current_user

from .schemas import SchoolCreate, SchoolUpdate, SchoolResponse
from .service import school_service

router = APIRouter(prefix="/schools",
    tags=["Schools"])


@router.post("", response_model=SchoolResponse)
async def create_school(
    request: SchoolCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await school_service.create_school(db, request)


@router.get("", response_model=list[SchoolResponse])
async def get_schools(
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await school_service.get_schools(db)


@router.get("/{school_id}", response_model=SchoolResponse)
async def get_school(
    school_id: UUID,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await school_service.get_school(db, school_id)


@router.patch("/{school_id}", response_model=SchoolResponse)
async def update_school(
    school_id: UUID,
    request: SchoolUpdate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await school_service.update_school(db, school_id, request)


@router.delete("/{school_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_school(
    school_id: UUID,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    await school_service.delete_school(db, school_id)