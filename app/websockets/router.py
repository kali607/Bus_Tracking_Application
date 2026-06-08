# from fastapi import (
#     APIRouter,
#     WebSocket,
#     WebSocketDisconnect
# )

# from .manager import manager


# router = APIRouter()


# @router.websocket("/ws")
# async def websocket_endpoint(
#     websocket: WebSocket
# ):

#     await manager.connect(
#         websocket
#     )

#     try:

#         while True:

#             data = await websocket.receive_text()

#             await manager.broadcast(
#                 f"Message: {data}"
#             )

#     except WebSocketDisconnect:

#         manager.disconnect(
#             websocket
#         )   




                       

                    #Tier-2&3

from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)

from .manager import manager

from app.websockets.auth import (
    authenticate_websocket
)

from app.core.database import (
    AsyncSessionLocal
)

router = APIRouter()


@router.websocket(
    "/ws/trips/{trip_id}"
)
async def trip_websocket(
    websocket: WebSocket,
    trip_id: str
):

    async with AsyncSessionLocal() as db:

        current_user = await authenticate_websocket(
            websocket,
            db
        )

        if not current_user:
            return

    await manager.connect(
        trip_id,
        str(current_user.id),
        websocket
)

    try:

        while True:

            data = await websocket.receive_text()

            await manager.broadcast_to_trip(
                trip_id,
                f"[{trip_id}] {data}"
            )

    except WebSocketDisconnect:

        manager.disconnect(
            trip_id,
            websocket
        )


@router.get("/ws/rooms")
async def get_rooms():

    return manager.get_room_info()