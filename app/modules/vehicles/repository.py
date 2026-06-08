from app.shared.base_repository import BaseRepository

from .models import Vehicle


class VehicleRepository(BaseRepository):
    model = Vehicle


vehicle_repository = VehicleRepository()