from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.core.jwt import decode_token

from app.modules.users.repository import UserRepository


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/verify-otp"
)


user_repository = UserRepository()


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
):

    payload = decode_token(token)

    token_type = payload.get("type")

    if token_type != "access":
        raise Exception("Invalid access token")

    user_id = payload.get("sub")

    user = await user_repository.get_by_id(
        db,
        user_id
    )

    return user