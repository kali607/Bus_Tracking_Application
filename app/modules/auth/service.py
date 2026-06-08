from datetime import datetime, timedelta, UTC

from fastapi import HTTPException, status

from app.core.config import settings

from app.core.security import (
    hash_value,
    verify_hash
)

from app.core.jwt import (
    create_access_token,
    create_refresh_token,
    decode_token
)

from app.utils.otp import generate_otp

from app.modules.users.repository import UserRepository

from app.modules.auth.repository import OTPRepository


user_repository = UserRepository()

otp_repository = OTPRepository()


class AuthService:

    async def send_otp(
        self,
        db,
        mobile_number: str
    ):

        user = await user_repository.get_by_mobile_number(
            db,
            mobile_number
        )

        # create user if not exists
        if not user:

            user = await user_repository.create_user(
                db,
                mobile_number
            )

        # generate otp
        otp = generate_otp()

        # print otp in terminal
        print(
            f"\n\n\n\nOTP for {mobile_number}: {otp}\n\n\n"
        )

        # hash otp
        otp_hash = hash_value(otp)

        # expiry
        expires_at = datetime.now(UTC) + timedelta(
            minutes=settings.OTP_EXPIRE_MINUTES
        )

        # store otp
        await otp_repository.create_otp(
            db=db,
            user_id=user.id,
            otp_hash=otp_hash,
            expires_at=expires_at
        )

        return {
            "message": "OTP sent successfully"
        }


    async def verify_otp(
        self,
        db,
        mobile_number: str,
        otp_code: str
    ):

        # find user
        user = await user_repository.get_by_mobile_number(
            db,
            mobile_number
        )

        if not user:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

        # get latest otp
        otp_record = await otp_repository.get_latest_otp(
            db,
            user.id
        )

        if not otp_record:

            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="OTP not found"
            )

        # check already used
        if otp_record.is_used:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="OTP already used"
            )

        # check expiry
        if otp_record.expires_at < datetime.now(UTC):

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="OTP expired"
            )

        # verify otp
        is_valid = verify_hash(
            otp_code,
            otp_record.otp_hash
        )

        if not is_valid:

            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid OTP"
            )

        # mark otp used
        otp_record.is_used = True

        # verify user mobile
        user.is_mobile_verified = True

        await db.commit()

        # generate tokens
        access_token = create_access_token(
            str(user.id)
        )

        refresh_token = create_refresh_token(
            str(user.id)
        )

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }


    async def refresh_access_token(
        self,
        refresh_token: str
    ):

        # decode refresh token
        payload = decode_token(
            refresh_token
        )

        # validate token type
        token_type = payload.get("type")

        if token_type != "refresh":

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token type"
            )

        # extract user id
        user_id = payload.get("sub")

        # generate new access token
        access_token = create_access_token(
            user_id
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }