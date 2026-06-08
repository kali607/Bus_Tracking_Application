from fastapi import HTTPException, status
from uuid import UUID

from .models import School
from .schemas import SchoolCreate, SchoolUpdate
from .repository import school_repository


class SchoolService:

    async def create_school(self, db, request: SchoolCreate):
        school = School(
            school_name=request.school_name,
            main_office_address=request.main_office_address
        )

        return await school_repository.create(db, school)

    async def get_school(self, db, school_id: UUID):
        school = await school_repository.get_by_id(db, school_id)

        if not school:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="School not found"
            )

        return school

    async def get_schools(self, db):
        return await school_repository.get_all(db)

    async def update_school(self, db, school_id: UUID, request: SchoolUpdate):
        school = await self.get_school(db, school_id)

        data = request.model_dump(exclude_unset=True)

        for key, value in data.items():
            setattr(school, key, value)

        await db.commit()
        await db.refresh(school)

        return school

    async def delete_school(self, db, school_id: UUID):
        school = await self.get_school(db, school_id)
        return await school_repository.delete(db, school)


school_service = SchoolService()