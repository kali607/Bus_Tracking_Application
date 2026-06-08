from app.shared.base_repository import BaseRepository

from .models import Driver


class DriverRepository(BaseRepository):
    model = Driver


driver_repository = DriverRepository()