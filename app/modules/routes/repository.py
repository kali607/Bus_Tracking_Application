from app.shared.base_repository import BaseRepository

from .models import Route


class RouteRepository(BaseRepository):
    model = Route


route_repository = RouteRepository()