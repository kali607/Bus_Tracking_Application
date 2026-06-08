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
    RouteCreate,
    RouteUpdate,
    RouteResponse
)

from .service import (
    route_service
)

router = APIRouter(
    prefix="/routes",
    tags=["Routes"]
)


@router.post(
    "",
    response_model=RouteResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_route(
    request: RouteCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_service.create_route(
        db,
        request
    )


@router.get(
    "",
    response_model=list[RouteResponse]
)
async def get_routes(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_service.get_routes(
        db
    )


@router.get(
    "/{route_id}",
    response_model=RouteResponse
)
async def get_route(
    route_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_service.get_route(
        db,
        route_id
    )


@router.patch(
    "/{route_id}",
    response_model=RouteResponse
)
async def update_route(
    route_id: UUID,
    request: RouteUpdate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await route_service.update_route(
        db,
        route_id,
        request
    )


@router.delete(
    "/{route_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_route(
    route_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    await route_service.delete_route(
        db,
        route_id
    )