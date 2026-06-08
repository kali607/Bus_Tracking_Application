from fastapi import FastAPI

from fastapi.middleware.cors import (
    CORSMiddleware
)

from fastapi.middleware.gzip import (
    GZipMiddleware
)

from app.core.middlewares.request_id import (
    RequestIDMiddleware
)

from app.core.middlewares.logging import (
    LoggingMiddleware
)

from app.core.middlewares.security_headers import (
    SecurityHeadersMiddleware
)

from app.core.middlewares.exception import (
    ExceptionMiddleware
)

from app.modules.auth.router import (
    router as auth_router
)

from app.modules.users.router import (
    router as users_router
)

from app.core import logging_config

from starlette.middleware.trustedhost import (
    TrustedHostMiddleware
)

from starlette.middleware.httpsredirect import (
    HTTPSRedirectMiddleware
)

from app.core.config import settings

from slowapi import Limiter

from app.core.rate_limiter import limiter

from app.modules.schools.router import router as schools_router 

from app.modules.branches.router import router as branches_router 

from app.modules.drivers.router import router as drivers_router 

from app.modules.parents.router import (
    router as parents_router
)

from app.modules.students.router import (
    router as students_router
)

from app.modules.student_parents.router import (
    router as student_parents_router
)

from app.modules.vehicles.router import (
    router as vehicles_router
)

from app.modules.routes.router import (
    router as routes_router
)

from app.modules.route_stops.router import (
    router as route_stops_router
)

from app.modules.trips.router import (
    router as trips_router
)

from app.modules.tracking_logs.router import (
    router as tracking_logs_router
)

from app.websockets.router import (
    router as websocket_router
)


app = FastAPI(
    title="Bus Tracking API"
)

# ---------- Built-in ----------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    GZipMiddleware,
    minimum_size=1000
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=settings.ALLOWED_HOSTS.split(",")
)


if settings.ENVIRONMENT == "production":

    app.add_middleware(
        HTTPSRedirectMiddleware
    )





# ---------- Custom ----------

app.add_middleware(
    RequestIDMiddleware
)

app.add_middleware(
    LoggingMiddleware
)

app.add_middleware(
    SecurityHeadersMiddleware
)

app.add_middleware(
    ExceptionMiddleware
)

# ---------- Routers ----------

app.include_router(auth_router)

app.include_router(users_router)

app.state.limiter = limiter

app.include_router(schools_router)


app.include_router(branches_router)

app.include_router(drivers_router)

app.include_router(parents_router)

app.include_router(
    students_router
)

app.include_router(
    student_parents_router
)

app.include_router(
    vehicles_router
)

app.include_router(
    routes_router
)

app.include_router(
    route_stops_router
)

app.include_router(
    trips_router
)

app.include_router(
    tracking_logs_router
)

app.include_router(
    websocket_router
)