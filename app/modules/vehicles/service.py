from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.branches.repository import (
    branch_repository
)

from .models import Vehicle
from .repository import (
    vehicle_repository
)
from .schemas import (
    VehicleCreate,
    VehicleUpdate
)


class VehicleService:

    async def create_vehicle(
        self,
        db,
        request: VehicleCreate
    ):

        branch = await branch_repository.get_by_id(
            db,
            request.branch_id
        )

        if not branch:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Branch not found"
            )

        existing_license = (
            await vehicle_repository.get_one_by_field(
                db,
                "license_plate_no",
                request.license_plate_no
            )
        )

        if existing_license:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="License plate already exists"
            )

        existing_chassis = (
            await vehicle_repository.get_one_by_field(
                db,
                "chassis_number",
                request.chassis_number
            )
        )

        if existing_chassis:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Chassis number already exists"
            )

        vehicle = Vehicle(
            branch_id=request.branch_id,
            license_plate_no=request.license_plate_no,
            chassis_number=request.chassis_number,
            seating_capacity=request.seating_capacity
        )

        return await vehicle_repository.create(
            db,
            vehicle
        )

    async def get_vehicle(
        self,
        db,
        vehicle_id: UUID
    ):

        vehicle = await vehicle_repository.get_by_id(
            db,
            vehicle_id
        )

        if not vehicle:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Vehicle not found"
            )

        return vehicle

    async def get_vehicles(
        self,
        db
    ):
        return await vehicle_repository.get_all(
            db
        )

    async def update_vehicle(
        self,
        db,
        vehicle_id: UUID,
        request: VehicleUpdate
    ):

        vehicle = await self.get_vehicle(
            db,
            vehicle_id
        )

        update_data = request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(
                vehicle,
                field,
                value
            )

        await db.commit()
        await db.refresh(vehicle)

        return vehicle

    async def delete_vehicle(
        self,
        db,
        vehicle_id: UUID
    ):

        vehicle = await self.get_vehicle(
            db,
            vehicle_id
        )

        await vehicle_repository.delete(
            db,
            vehicle
        )


vehicle_service = VehicleService()