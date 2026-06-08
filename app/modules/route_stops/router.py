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
    RouteStopCreate,
    RouteStopUpdate,
    RouteStopResponse
)

from .service import (
    route_stop_service
)

router = APIRouter(
    prefix="/route-stops",
    tags=["Route Stops"]
)


@router.post(
    "",
    response_model=RouteStopResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_route_stop(
    request: RouteStopCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_stop_service.create_route_stop(
        db,
        request
    )


@router.get(
    "",
    response_model=list[RouteStopResponse]
)
async def get_route_stops(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_stop_service.get_route_stops(
        db
    )


@router.get(
    "/{route_stop_id}",
    response_model=RouteStopResponse
)
async def get_route_stop(
    route_stop_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_stop_service.get_route_stop(
        db,
        route_stop_id
    )


@router.patch(
    "/{route_stop_id}",
    response_model=RouteStopResponse
)
async def update_route_stop(
    route_stop_id: UUID,
    request: RouteStopUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_stop_service.update_route_stop(
        db,
        route_stop_id,
        request
    )


@router.delete(
    "/{route_stop_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_route_stop(
    route_stop_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    await route_stop_service.delete_route_stop(
        db,
        route_stop_id
    )