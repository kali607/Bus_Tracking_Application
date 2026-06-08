from fastapi import (
    WebSocket,
    status
)

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.jwt import (
    decode_token
)

from app.modules.users.repository import (
    user_repository
)

from jose import JWTError

async def authenticate_websocket(
    websocket: WebSocket,
    db: AsyncSession
):

    auth_header = websocket.headers.get(
        "Authorization"
    )

    if not auth_header:

        await websocket.close(
            code=status.WS_1008_POLICY_VIOLATION
        )

        return None

    if not auth_header.startswith(
        "Bearer "
    ):

        await websocket.close(
            code=status.WS_1008_POLICY_VIOLATION
        )

        return None

    token = auth_header.replace(
        "Bearer ",
        ""
    )

    try:

        payload = decode_token(
            token
        )

        user_id = payload.get(
            "sub"
        )

        if not user_id:

            await websocket.close(
                code=status.WS_1008_POLICY_VIOLATION
            )

            return None

        user = await user_repository.get_by_id(
            db,
            user_id
        )

        if not user:

            await websocket.close(
                code=status.WS_1008_POLICY_VIOLATION
            )

            return None

        if not user.is_active:

            await websocket.close(
                code=status.WS_1008_POLICY_VIOLATION
            )

            return None

        return user

    except JWTError:

        await websocket.close(
            code=status.WS_1008_POLICY_VIOLATION
        )

        return None



