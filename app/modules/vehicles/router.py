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
    VehicleCreate,
    VehicleUpdate,
    VehicleResponse
)

from .service import (
    vehicle_service
)

router = APIRouter(
    prefix="/vehicles",
    tags=["Vehicles"]
)


@router.post(
    "",
    response_model=VehicleResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_vehicle(
    request: VehicleCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await vehicle_service.create_vehicle(
        db,
        request
    )


@router.get(
    "",
    response_model=list[VehicleResponse]
)
async def get_vehicles(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await vehicle_service.get_vehicles(
        db
    )


@router.get(
    "/{vehicle_id}",
    response_model=VehicleResponse
)
async def get_vehicle(
    vehicle_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await vehicle_service.get_vehicle(
        db,
        vehicle_id
    )


@router.patch(
    "/{vehicle_id}",
    response_model=VehicleResponse
)
async def update_vehicle(
    vehicle_id: UUID,
    request: VehicleUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await vehicle_service.update_vehicle(
        db,
        vehicle_id,
        request
    )


@router.delete(
    "/{vehicle_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_vehicle(
    vehicle_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    await vehicle_service.delete_vehicle(
        db,
        vehicle_id
    )