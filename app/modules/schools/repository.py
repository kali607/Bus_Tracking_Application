from app.shared.base_repository import BaseRepository
from .models import School


class SchoolRepository(BaseRepository):
    model = School


school_repository = SchoolRepository()