from uuid import UUID

from fastapi import (
    HTTPException,
    status
)

from app.modules.branches.repository import (
    branch_repository
)

from .models import Student
from .repository import (
    student_repository
)
from .schemas import (
    StudentCreate,
    StudentUpdate
)


class StudentService:

    async def create_student(
        self,
        db,
        request: StudentCreate
    ):

        branch = await branch_repository.get_by_id(
            db,
            request.branch_id
        )

        if not branch:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Branch not found"
            )

        admission_exists = await student_repository.exists(
            db,
            "admission_number",
            request.admission_number
        )

        if admission_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Admission number already exists"
            )

        rfid_exists = await student_repository.exists(
            db,
            "rfid_card_number",
            request.rfid_card_number
        )

        if rfid_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="RFID already exists"
            )

        student = Student(
            branch_id=request.branch_id,
            admission_number=request.admission_number,
            first_name=request.first_name,
            last_name=request.last_name,
            grade_level=request.grade_level,
            rfid_card_number=request.rfid_card_number
        )

        return await student_repository.create(
            db,
            student
        )

    async def get_student(
        self,
        db,
        student_id: UUID
    ):

        student = await student_repository.get_by_id(
            db,
            student_id
        )

        if not student:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found"
            )

        return student

    async def get_students(
        self,
        db
    ):
        return await student_repository.get_all(db)

    async def update_student(
        self,
        db,
        student_id: UUID,
        request: StudentUpdate
    ):

        student = await self.get_student(
            db,
            student_id
        )

        update_data = request.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(
                student,
                field,
                value
            )

        await db.commit()
        await db.refresh(student)

        return student

    async def delete_student(
        self,
        db,
        student_id: UUID
    ):

        student = await self.get_student(
            db,
            student_id
        )

        await student_repository.delete(
            db,
            student
        )


student_service = StudentService()