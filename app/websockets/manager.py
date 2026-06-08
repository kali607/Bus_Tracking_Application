# from fastapi import WebSocket


# class ConnectionManager:

#     def __init__(self):
#         self.active_connections: list[WebSocket] = []


#     async def connect(
#         self,
#         websocket: WebSocket
#     ):

#         await websocket.accept()

#         self.active_connections.append(
#             websocket
#         )


#     def disconnect(
#         self,
#         websocket: WebSocket
#     ):
#         if websocket in self.active_connections:
#             self.active_connections.remove(
#             websocket
#             )


#     async def send_personal_message(
#         self,
#         message: str,
#         websocket: WebSocket
#     ):

#         await websocket.send_text(
#             message
#         )


#     async def broadcast(
#         self,
#         message: str
#     ):

#         for connection in self.active_connections:

#             await connection.send_text(
#                 message
#             )


# manager = ConnectionManager()




                    #Tier-2&3

from fastapi import WebSocket


class ConnectionManager:

    def __init__(self):

        self.active_connections: dict[str,list[dict]] = {}


    async def connect(
        self,
        trip_id: str,
        user_id: str,
        websocket: WebSocket
    ):

        await websocket.accept()

        if trip_id not in self.active_connections:

            self.active_connections[
                trip_id
            ] = []

        self.active_connections[
            trip_id
        ].append(
            {
                "user_id": user_id,
                "websocket": websocket
            }
        )


    def disconnect(
        self,
        trip_id: str,
        websocket: WebSocket
    ):

        if trip_id not in self.active_connections:
            return

        if websocket in self.active_connections[
        trip_id
    ]:
            self.active_connections[
            trip_id
            ].remove(
            websocket
        )

        if not self.active_connections[trip_id]:

            del self.active_connections[
                trip_id
            ]


    async def send_personal_message(
        self,
        message: str,
        websocket: WebSocket
    ):

        await websocket.send_text(
            message
        )


    async def broadcast_to_trip(
        self,
        trip_id: str,
        message: str
    ):

        if trip_id not in self.active_connections:
            return

        for connection in self.active_connections[
        trip_id
        ]:

            await connection[
                "websocket"
            ].send_text(
                message
            )

    def get_room_info(self):
        result = {}
        for (trip_id,connections) in self.active_connections.items():
            result[
                trip_id
            ] = [

                connection[
                    "user_id"
                ]

                for connection in connections
            ]

        return result


manager = ConnectionManager()