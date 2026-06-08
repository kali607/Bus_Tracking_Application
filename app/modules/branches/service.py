from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from .models import Branch
from .schemas import (
    BranchCreate,
    BranchUpdate
)
from .repository import (
    branch_repository
)

from app.modules.schools.repository import (
    school_repository
)


class BranchService:

    async def create_branch(
        self,
        db,
        request: BranchCreate
    ):

        school = await school_repository.get_by_id(
            db,
            request.school_id
        )

        if not school:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="School not found"
            )

        branch = Branch(
            school_id=request.school_id,
            branch_name=request.branch_name,
            branch_address=request.branch_address
        )

        return await branch_repository.create(
            db,
            branch
        )

    async def get_branch(
        self,
        db,
        branch_id: UUID
    ):

        branch = await branch_repository.get_by_id(
            db,
            branch_id
        )

        if not branch:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Branch not found"
            )

        return branch

    async def get_branches(
        self,
        db
    ):
        return await branch_repository.get_all(
            db
        )

    async def update_branch(
        self,
        db,
        branch_id: UUID,
        request: BranchUpdate
    ):

        branch = await self.get_branch(
            db,
            branch_id
        )

        data = request.model_dump(
            exclude_unset=True
        )

        for field, value in data.items():
            setattr(
                branch,
                field,
                value
            )

        await db.commit()

        await db.refresh(branch)

        return branch

    async def delete_branch(
        self,
        db,
        branch_id: UUID
    ):

        branch = await self.get_branch(
            db,
            branch_id
        )

        await branch_repository.delete(
            db,
            branch
        )


branch_service = BranchService()