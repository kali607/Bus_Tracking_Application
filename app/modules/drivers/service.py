from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.users.repository import (
    user_repository
)

from .models import Driver
from .repository import (
    driver_repository
)
from .schemas import (
    DriverCreate,
    DriverUpdate
)


class DriverService:

    async def create_driver(
        self,
        db,
        request: DriverCreate
    ):

        user = await user_repository.get_by_id(
            db,
            request.user_id
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        existing_driver = await driver_repository.get_one_by_field(
            db,
            "user_id",
            request.user_id
        )

        if existing_driver:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Driver already exists"
            )

        driver = Driver(
            user_id=request.user_id,
            commercial_license_no=request.commercial_license_no
        )

        return await driver_repository.create(
            db,
            driver
        )

    async def get_driver(
        self,
        db,
        driver_id: UUID
    ):

        driver = await driver_repository.get_by_id(
            db,
            driver_id
        )

        if not driver:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Driver not found"
            )

        return driver

    async def get_drivers(
        self,
        db
    ):
        return await driver_repository.get_all(db)

    async def update_driver(
        self,
        db,
        driver_id: UUID,
        request: DriverUpdate
    ):

        driver = await self.get_driver(
            db,
            driver_id
        )

        data = request.model_dump(
            exclude_unset=True
        )

        for field, value in data.items():
            setattr(
                driver,
                field,
                value
            )

        await db.commit()

        await db.refresh(driver)

        return driver

    async def delete_driver(
        self,
        db,
        driver_id: UUID
    ):

        driver = await self.get_driver(
            db,
            driver_id
        )

        await driver_repository.delete(
            db,
            driver
        )


driver_service = DriverService()