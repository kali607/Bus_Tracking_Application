from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.branches.repository import (
    branch_repository
)

from .models import Route
from .repository import (
    route_repository
)
from .schemas import (
    RouteCreate,
    RouteUpdate
)


class RouteService:

    async def create_route(
        self,
        db,
        request: RouteCreate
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

        route = Route(
            branch_id=request.branch_id,
            route_name=request.route_name,
            start_location_name=request.start_location_name,
            end_location_name=request.end_location_name
        )

        return await route_repository.create(
            db,
            route
        )

    async def get_route(
        self,
        db,
        route_id: UUID
    ):

        route = await route_repository.get_by_id(
            db,
            route_id
        )

        if not route:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Route not found"
            )

        return route

    async def get_routes(
        self,
        db
    ):
        return await route_repository.get_all(
            db
        )

    async def update_route(
        self,
        db,
        route_id: UUID,
        request: RouteUpdate
    ):

        route = await self.get_route(
            db,
            route_id
        )

        update_data = request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(
                route,
                field,
                value
            )

        await db.commit()
        await db.refresh(route)

        return route

    async def delete_route(
        self,
        db,
        route_id: UUID
    ):

        route = await self.get_route(
            db,
            route_id
        )

        await route_repository.delete(
            db,
            route
        )


route_service = RouteService()