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
    DriverCreate,
    DriverUpdate,
    DriverResponse
)
from .service import (
    driver_service
)

router = APIRouter(
    prefix="/drivers",
    tags=["Drivers"]
)


@router.post(
    "",
    response_model=DriverResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_driver(
    request: DriverCreate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await driver_service.create_driver(
        db,
        request
    )


@router.get(
    "",
    response_model=list[DriverResponse]
)
async def get_drivers(
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await driver_service.get_drivers(db)


@router.get(
    "/{driver_id}",
    response_model=DriverResponse
)
async def get_driver(
    driver_id: UUID,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await driver_service.get_driver(
        db,
        driver_id
    )


@router.patch(
    "/{driver_id}",
    response_model=DriverResponse
)
async def update_driver(
    driver_id: UUID,
    request: DriverUpdate,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    return await driver_service.update_driver(
        db,
        driver_id,
        request
    )


@router.delete(
    "/{driver_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_driver(
    driver_id: UUID,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    await driver_service.delete_driver(
        db,
        driver_id
    )