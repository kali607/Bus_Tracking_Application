from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.students.repository import (
    student_repository
)

from app.modules.parents.repository import (
    parent_repository
)

from .models import StudentParent
from .repository import (
    student_parent_repository
)
from .schemas import (
    StudentParentCreate,
    StudentParentUpdate
)


class StudentParentService:

    async def create_student_parent(
        self,
        db,
        request: StudentParentCreate
    ):

        student = await student_repository.get_by_id(
            db,
            request.student_id
        )

        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found"
            )

        parent = await parent_repository.get_by_id(
            db,
            request.parent_id
        )

        if not parent:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Parent not found"
            )

        
        existing_link = await student_parent_repository.get_by_student_and_parent(
        db,
        request.student_id,
        request.parent_id
        )

        if existing_link:
            raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Student and parent already linked"
        )
    
        student_parent = StudentParent(
            student_id=request.student_id,
            parent_id=request.parent_id,
            relationship_type=request.relationship_type,
            is_primary_contact=request.is_primary_contact
        )

        return await student_parent_repository.create(
            db,
            student_parent
        )

    async def get_student_parent(
        self,
        db,
        student_parent_id: UUID
    ):

        student_parent = await student_parent_repository.get_by_id(
            db,
            student_parent_id
        )

        if not student_parent:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="StudentParent not found"
            )

        return student_parent

    async def get_student_parents(
        self,
        db
    ):
        return await student_parent_repository.get_all(
            db
        )

    async def update_student_parent(
        self,
        db,
        student_parent_id: UUID,
        request: StudentParentUpdate
    ):

        student_parent = await self.get_student_parent(
            db,
            student_parent_id
        )

        update_data = request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(
                student_parent,
                field,
                value
            )

        await db.commit()
        await db.refresh(student_parent)

        return student_parent

    async def delete_student_parent(
        self,
        db,
        student_parent_id: UUID
    ):

        student_parent = await self.get_student_parent(
            db,
            student_parent_id
        )

        await student_parent_repository.delete(
            db,
            student_parent
        )


student_parent_service = StudentParentService()