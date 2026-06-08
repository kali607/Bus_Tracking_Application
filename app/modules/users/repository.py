from sqlalchemy import select

from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.users.models import User


class UserRepository:

    async def get_by_mobile_number(
        self,
        db: AsyncSession,
        mobile_number: str
    ):

        result = await db.execute(
            select(User).where(
                User.mobile_number == mobile_number
            )
        )

        return result.scalars().first()


    async def create_user(
        self,
        db: AsyncSession,
        mobile_number: str
    ):

        user = User(
            mobile_number=mobile_number
        )

        db.add(user)

        await db.commit()

        await db.refresh(user)

        return user
    

    async def get_by_id(
    self,
    db,
    user_id
):
        result = await db.execute(
        select(User).where(
            User.id == user_id
        )
    )

        return result.scalars().first()
    
user_repository = UserRepository()