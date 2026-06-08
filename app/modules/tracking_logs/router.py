from uuid import UUID

from fastapi import (
    APIRouter,
    Depends,
    status
)

from sqlalchemy.ext.asyncio import (
    AsyncSession
)

from app.core.database import (
    get_db
)

from .schemas import (
    TrackingLogCreate,
    TrackingLogResponse
)

from .service import (
    tracking_log_service
)


router = APIRouter(prefix="/tracking-logs",
    tags=["Tracking Logs"])


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=TrackingLogResponse
)
async def create_tracking_log(
    request: TrackingLogCreate,
    db: AsyncSession = Depends(
        get_db
    )
):

    return await (
        tracking_log_service.create_tracking_log(
            db,
            request
        )
    )


@router.get(
    "",
    response_model=list[
        TrackingLogResponse
    ]
)
async def get_tracking_logs(
    db: AsyncSession = Depends(
        get_db
    )
):

    return await (
        tracking_log_service
        .get_tracking_logs(
            db
        )
    )


@router.get(
    "/latest/{trip_id}",
    response_model=TrackingLogResponse
)
async def get_latest_tracking_log(
    trip_id: UUID,
    db: AsyncSession = Depends(
        get_db
    )
):

    return await (
        tracking_log_service
        .get_latest_tracking_log(
            db,
            trip_id
        )
    )


@router.get(
    "/{tracking_log_id}",
    response_model=TrackingLogResponse
)
async def get_tracking_log(
    tracking_log_id: UUID,
    db: AsyncSession = Depends(
        get_db
    )
):

    return await (
        tracking_log_service
        .get_tracking_log(
            db,
            tracking_log_id
        )
    )