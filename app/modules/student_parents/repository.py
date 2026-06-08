from sqlalchemy import select

from app.shared.base_repository import BaseRepository

from .models import StudentParent


class StudentParentRepository(BaseRepository):
    model = StudentParent

    async def get_by_student_and_parent(
        self,
        db,
        student_id,
        parent_id
    ):
        result = await db.execute(
            select(StudentParent).where(
                StudentParent.student_id == student_id,
                StudentParent.parent_id == parent_id
            )
        )

        return result.scalars().first()


student_parent_repository = StudentParentRepository()