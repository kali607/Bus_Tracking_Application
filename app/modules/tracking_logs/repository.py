from app.modules.tracking_logs.models import (
    TrackingLog
)
from app.shared.base_repository import BaseRepository
from sqlalchemy import select,desc
from .models import TrackingLog

class TrackingLogRepository(BaseRepository):
    model = TrackingLog

    async def get_latest_by_trip(
        self,
        db,
        trip_id
    ):

        result = await db.execute(
            select(
                TrackingLog
            )
            .where(
                TrackingLog.trip_id == trip_id
            )
            .order_by(
                desc(
                    TrackingLog.pinged_at
                )
            )
            .limit(1)
        )

        return result.scalar_one_or_none()

    
tracking_log_repository = (
    TrackingLogRepository()
)