from sqlalchemy import select

from app.shared.base_repository import BaseRepository

from .models import RouteStop


class RouteStopRepository(BaseRepository):
    model = RouteStop

    async def get_by_route_and_sequence(
        self,
        db,
        route_id,
        sequence
    ):
        result = await db.execute(
            select(RouteStop).where(
                RouteStop.route_id == route_id,
                RouteStop.stop_sequence_order == sequence
            )
        )

        return result.scalars().first()


route_stop_repository = RouteStopRepository()