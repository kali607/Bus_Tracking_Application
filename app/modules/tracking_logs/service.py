import json

from datetime import (
    datetime,
    timezone
)

from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.trips.repository import (
    trip_repository
)

from app.websockets.manager import (
    manager
)

from .models import TrackingLog

from .repository import (
    tracking_log_repository
)

from .schemas import (
    TrackingLogCreate
)


class TrackingLogService:

    async def create_tracking_log(
        self,
        db,
        request: TrackingLogCreate
    ):

        trip = await trip_repository.get_by_id(
            db,
            request.trip_id
        )

        if not trip:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Trip not found"
            )

        if trip.trip_status != "IN_PROGRESS":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Trip is not in progress"
            )

        tracking_log = TrackingLog(
            trip_id=trip.id,
            vehicle_id=trip.vehicle_id,
            current_latitude=request.current_latitude,
            current_longitude=request.current_longitude,
            pinged_at=datetime.now(
                timezone.utc
            )
        )

        tracking_log = (
        await tracking_log_repository.create(
            db,
            tracking_log
        )
    )

        payload = json.dumps(
            {
                "trip_id": str(
                    tracking_log.trip_id
                ),
                "vehicle_id": str(
                    tracking_log.vehicle_id
                ),
                "current_latitude": (
                    tracking_log.current_latitude
                ),
                "current_longitude": (
                    tracking_log.current_longitude
                ),
                "pinged_at": (
                    tracking_log.pinged_at.isoformat()
                )
            }
        )

        await manager.broadcast_to_trip(
            str(
                tracking_log.trip_id
            ),
            payload
        )

        return tracking_log

    async def get_tracking_log(
        self,
        db,
        tracking_log_id: UUID
    ):

        tracking_log = (
            await tracking_log_repository.get_by_id(
                db,
                tracking_log_id
            )
        )

        if not tracking_log:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tracking log not found"
            )

        return tracking_log

    async def get_tracking_logs(
        self,
        db
    ):

        return await (
            tracking_log_repository.get_all(
                db
            )
        )

    async def get_latest_tracking_log(
        self,
        db,
        trip_id: UUID
    ):

        tracking_log = (
            await tracking_log_repository
            .get_latest_by_trip(
                db,
                trip_id
            )
        )

        if not tracking_log:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No tracking logs found"
            )

        return tracking_log


tracking_log_service = (
    TrackingLogService()
)