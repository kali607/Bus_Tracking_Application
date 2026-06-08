import time
import logging

from starlette.middleware.base import BaseHTTPMiddleware


logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):

        start_time = time.perf_counter()

        response = await call_next(request)

        duration = round(
            (time.perf_counter() - start_time) * 1000,
            2
        )

        request_id = getattr(
            request.state,
            "request_id",
            "unknown"
        )

        logger.info(
            f"[{request_id}] "
            f"{request.method} "
            f"{request.url.path} "
            f"{response.status_code} "
            f"{duration}ms"
        )
        
        return response