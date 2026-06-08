from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.routes.repository import (
    route_repository
)

from .models import RouteStop
from .repository import (
    route_stop_repository
)
from .schemas import (
    RouteStopCreate,
    RouteStopUpdate
)


class RouteStopService:

    async def create_route_stop(
        self,
        db,
        request: RouteStopCreate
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

        existing_sequence = (
            await route_stop_repository.get_by_route_and_sequence(
                db,
                request.route_id,
                request.stop_sequence_order
            )
        )

        if existing_sequence:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Stop sequence already exists for this route"
            )

        route_stop = RouteStop(
            route_id=request.route_id,
            stop_name=request.stop_name,
            stop_latitude=request.stop_latitude,
            stop_longitude=request.stop_longitude,
            stop_sequence_order=request.stop_sequence_order
        )

        return await route_stop_repository.create(
            db,
            route_stop
        )

    async def get_route_stop(
        self,
        db,
        route_stop_id: UUID
    ):

        route_stop = await route_stop_repository.get_by_id(
            db,
            route_stop_id
        )

        if not route_stop:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Route stop not found"
            )

        return route_stop

    async def get_route_stops(
        self,
        db
    ):
        return await route_stop_repository.get_all(
            db
        )

    async def update_route_stop(
        self,
        db,
        route_stop_id: UUID,
        request: RouteStopUpdate
    ):

        route_stop = await self.get_route_stop(
            db,
            route_stop_id
        )

        update_data = request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(
                route_stop,
                field,
                value
            )

        await db.commit()
        await db.refresh(route_stop)

        return route_stop

    async def delete_route_stop(
        self,
        db,
        route_stop_id: UUID
    ):

        route_stop = await self.get_route_stop(
            db,
            route_stop_id
        )

        await route_stop_repository.delete(
            db,
            route_stop
        )


route_stop_service = RouteStopService()