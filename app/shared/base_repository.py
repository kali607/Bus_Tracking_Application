from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

class BaseRepository:

    model = None  # will be defined in child classes

    async def create(self, db: AsyncSession, obj):
        db.add(obj)
        await db.commit()
        await db.refresh(obj)
        return obj

    async def get_by_id(self, db: AsyncSession, id_):
        result = await db.execute(
            select(self.model).where(self.model.id == id_)
        )
        return result.scalar_one_or_none()

    async def get_all(self, db: AsyncSession):
        result = await db.execute(
            select(self.model)
        )
        return result.scalars().all()

    async def delete(self, db: AsyncSession, obj):
        await db.delete(obj)
        await db.commit()


    async def get_one_by_field(
    self,
    db,
    field_name: str,
    value
    ):
        field = getattr(
        self.model,
        field_name
    )

        result = await db.execute(
        select(self.model).where(
            field == value
        )
    )
        return result.scalar_one_or_none()
    

    async def exists(
    self,
    db,
    field_name: str,
    value
):
        field = getattr(
        self.model,
        field_name
    )

        result = await db.execute(
        select(self.model).where(
            field == value
        )
    )
        return result.scalar_one_or_none() is not None