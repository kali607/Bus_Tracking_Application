from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.shared.base_repository import BaseRepository

from .models import Branch


class BranchRepository(BaseRepository):
    model = Branch


branch_repository = BranchRepository()