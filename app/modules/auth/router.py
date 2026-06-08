from fastapi import (
    APIRouter,
    Depends,
    status,
    Request
)

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.modules.auth.schemas import (
    SendOTPRequest,
    VerifyOTPRequest,
    RefreshTokenRequest,
    TokenResponse,
    AccessTokenResponse
)

from app.modules.auth.service import AuthService

from app.core.rate_limiter import limiter

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


auth_service = AuthService()


@router.post(
    "/send-otp",
    status_code=status.HTTP_200_OK
)
@limiter.limit("3/5minute")
async def send_otp(
    request:Request,
    payload: SendOTPRequest,
    db: AsyncSession = Depends(get_db)
):

    return await auth_service.send_otp(
        db=db,
        mobile_number=payload.mobile_number
    )


@router.post(
    "/verify-otp",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK
)
@limiter.limit("10/5minute")
async def verify_otp(
    request:Request,
    payload: VerifyOTPRequest,
    db: AsyncSession = Depends(get_db)
):

    return await auth_service.verify_otp(
        db=db,
        mobile_number=payload.mobile_number,
        otp_code=payload.otp_code
    )

@router.post(
    "/refresh",
    response_model=AccessTokenResponse,
    status_code=status.HTTP_200_OK
)
@limiter.limit("20/minute")
async def refresh_token(
    request:Request,
    payload: RefreshTokenRequest
):

    return await auth_service.refresh_access_token(
        payload.refresh_token
    )

