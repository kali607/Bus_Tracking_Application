from sqlalchemy import select

from app.shared.base_repository import BaseRepository

from .models import Trip


class TripRepository(BaseRepository):
    model = Trip

    async def get_active_trip_by_driver(
        self,
        db,
        driver_id
    ):
        result = await db.execute(
            select(Trip).where(
                Trip.driver_id == driver_id,
                Trip.trip_status == "IN_PROGRESS"
            )
        )

        return result.scalars().first()

    async def get_active_trip_by_vehicle(
        self,
        db,
        vehicle_id
    ):
        result = await db.execute(
            select(Trip).where(
                Trip.vehicle_id == vehicle_id,
                Trip.trip_status == "IN_PROGRESS"
            )
        )

        return result.scalars().first()


trip_repository = TripRepository()