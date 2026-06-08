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
    TripCreate,
    TripResponse
)

from .service import (
    trip_service
)

router = APIRouter(
    prefix="/trips",
    tags=["Trips"]
)


@router.post(
    "",
    response_model=TripResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_trip(
    request: TripCreate,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await trip_service.create_trip(
        db,
        request
    )


@router.get(
    "",
    response_model=list[TripResponse]
)
async def get_trips(
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await trip_service.get_trips(
        db
    )


@router.get(
    "/{trip_id}",
    response_model=TripResponse
)
async def get_trip(
    trip_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await trip_service.get_trip(
        db,
        trip_id
    )


# @router.patch(
#     "/{trip_id}",
#     response_model=TripResponse
# )
# async def update_trip(
#     trip_id: UUID,
#     request: TripUpdate,
#     db: AsyncSession = Depends(get_db),
#     current_user=Depends(get_current_user)
# ):
#     return await trip_service.update_trip(
#         db,
#         trip_id,
#         request
#     )


@router.delete(
    "/{trip_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_trip(
    trip_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    await trip_service.delete_trip(
        db,
        trip_id
    )


@router.post(
    "/{trip_id}/start",
    response_model=TripResponse
)
async def start_trip(
    trip_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await trip_service.start_trip(
        db,
        trip_id
    )


@router.post(
    "/{trip_id}/complete",
    response_model=TripResponse
)
async def complete_trip(
    trip_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await trip_service.complete_trip(
        db,
        trip_id
    )


@router.post(
    "/{trip_id}/cancel",
    response_model=TripResponse
)
async def cancel_trip(
    trip_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return await trip_service.cancel_trip(
        db,
        trip_id
    )