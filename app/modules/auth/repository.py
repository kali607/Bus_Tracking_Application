from sqlalchemy import select

from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.auth.models import OTPVerification


class OTPRepository:

    async def create_otp(
        self,
        db: AsyncSession,
        user_id,
        otp_hash,
        expires_at
    ):

        otp = OTPVerification(
            user_id=user_id,
            otp_hash=otp_hash,
            expires_at=expires_at
        )

        db.add(otp)

        await db.commit()

        await db.refresh(otp)

        return otp


    async def get_latest_otp(
        self,
        db: AsyncSession,
        user_id
    ):

        result = await db.execute(
            select(OTPVerification)
            .where(
                OTPVerification.user_id == user_id
            )
            .order_by(
                OTPVerification.created_at.desc()
            )
        )

        return result.scalars().first()