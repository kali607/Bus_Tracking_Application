import logging

from fastapi import (
    HTTPException,
    Request
)

from fastapi.responses import (
    JSONResponse
)

from starlette.middleware.base import (
    BaseHTTPMiddleware
)


logger = logging.getLogger("__name__")


class ExceptionMiddleware(
    BaseHTTPMiddleware
):

    async def dispatch(
        self,
        request: Request,
        call_next
    ):

        try:

            return await call_next(request)

        except HTTPException:
            raise

        except Exception as exc:
            logger.exception(
                f"Unhandled Exception: {exc}"
            )

            return JSONResponse(
                status_code=500,
                content={
                    "detail": (
                        "Internal Server Error"
                    )
                }
            )