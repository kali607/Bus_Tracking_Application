from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.users.repository import (
    user_repository
)

from .models import Parent
from .repository import (
    parent_repository
)
from .schemas import (
    ParentCreate,
    ParentUpdate
)


class ParentService:

    async def create_parent(
        self,
        db,
        request: ParentCreate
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

        existing_parent = await parent_repository.get_one_by_field(
            db,
            "user_id",
            request.user_id
        )

        if existing_parent:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Parent already exists"
            )

        parent = Parent(
            user_id=request.user_id,
            home_address=request.home_address
        )

        return await parent_repository.create(
            db,
            parent
        )

    async def get_parent(
        self,
        db,
        parent_id: UUID
    ):

        parent = await parent_repository.get_by_id(
            db,
            parent_id
        )

        if not parent:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Parent not found"
            )

        return parent

    async def get_parents(
        self,
        db
    ):
        return await parent_repository.get_all(
            db
        )

    async def update_parent(
        self,
        db,
        parent_id: UUID,
        request: ParentUpdate
    ):

        parent = await self.get_parent(
            db,
            parent_id
        )

        update_data = request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(
                parent,
                field,
                value
            )

        await db.commit()

        await db.refresh(parent)

        return parent

    async def delete_parent(
        self,
        db,
        parent_id: UUID
    ):

        parent = await self.get_parent(
            db,
            parent_id
        )

        await parent_repository.delete(
            db,
            parent
        )


parent_service = ParentService()