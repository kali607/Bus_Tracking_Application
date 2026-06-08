from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.routes.repository import (
    route_repository
)

from app.modules.vehicles.repository import (
    vehicle_repository
)

from app.modules.drivers.repository import (
    driver_repository
)

from .models import Trip
from .repository import (
    trip_repository
)
from .schemas import TripCreate
from datetime import datetime, timezone

class TripService:

    async def create_trip(
        self,
        db,
        request: TripCreate
    ):

        route = await route_repository.get_by_id(
            db,
            request.route_id
        )

        if not route:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Route not found"
            )

        vehicle = await vehicle_repository.get_by_id(
            db,
            request.vehicle_id
        )

        if not vehicle:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehicle not found"
            )

        driver = await driver_repository.get_by_id(
            db,
            request.driver_id
        )

        if not driver:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Driver not found"
            )
        active_driver_trip = (
        await trip_repository.get_active_trip_by_driver(
            db,
            request.driver_id
        )
        )

        if active_driver_trip:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Driver already has an active trip"
            )
        active_vehicle_trip = (
            await trip_repository.get_active_trip_by_vehicle(
                db,
                request.vehicle_id
            )
        )

        if active_vehicle_trip:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Vehicle already has an active trip"
            )      
         
        trip = Trip(
            route_id=request.route_id,
            vehicle_id=request.vehicle_id,
            driver_id=request.driver_id,
            trip_status="NOT_STARTED"
        )

        return await trip_repository.create(
            db,
            trip
        )

    async def get_trip(
        self,
        db,
        trip_id: UUID
    ):

        trip = await trip_repository.get_by_id(
            db,
            trip_id
        )

        if not trip:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Trip not found"
            )

        return trip

    async def get_trips(
        self,
        db
    ):
        return await trip_repository.get_all(
            db
        )

    

    async def delete_trip(
        self,
        db,
        trip_id: UUID
    ):

        trip = await self.get_trip(
            db,
            trip_id
        )

        await trip_repository.delete(
            db,
            trip
        )

    async def start_trip(
        self,
        db,
        trip_id: UUID
    ):
        trip = await self.get_trip(
            db,
            trip_id
        )

        if trip.trip_status != "NOT_STARTED":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Trip already started or completed"
            )

        active_driver_trip = (
            await trip_repository.get_active_trip_by_driver(
                db,
                trip.driver_id
            )
        )

        if active_driver_trip:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Driver already has an active trip"
            )

        active_vehicle_trip = (
            await trip_repository.get_active_trip_by_vehicle(
                db,
                trip.vehicle_id
            )
        )

        if active_vehicle_trip:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Vehicle already has an active trip"
            )

        trip.trip_status = "IN_PROGRESS"

        trip.started_at = datetime.now(
            timezone.utc
        )

        await db.commit()

        await db.refresh(trip)

        return trip
    

    async def complete_trip(
    self,
    db,
    trip_id: UUID
    ):
        trip = await self.get_trip(
        db,
        trip_id
    )

        if trip.trip_status != "IN_PROGRESS":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Trip is not in progress"
            )

        trip.trip_status = "COMPLETED"

        trip.ended_at = datetime.now(
            timezone.utc
        )

        await db.commit()

        await db.refresh(trip)

        return trip


    async def cancel_trip(
    self,
    db,
    trip_id: UUID
):
        trip = await self.get_trip(
        db,
        trip_id
    )

        if trip.trip_status == "COMPLETED":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Completed trip cannot be cancelled"
            )

        trip.trip_status = "CANCELLED"

        await db.commit()

        await db.refresh(trip)

        return trip
    
trip_service = TripService()