from app.shared.base_repository import BaseRepository

from .models import Parent


class ParentRepository(BaseRepository):
    model = Parent


parent_repository = ParentRepository()