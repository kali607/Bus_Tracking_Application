from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict
)
from typing import Literal

class Settings(BaseSettings):

    PROJECT_NAME: str = "Bus Tracking Backend"

    DATABASE_URL: str

    JWT_SECRET_KEY: str

    JWT_ALGORITHM: Literal["HS256"] = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15

    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    OTP_EXPIRE_MINUTES: int = 5

    ENVIRONMENT: Literal[
        "development",
        "production"
    ] = "development"   #with literal -->validation is exists like(only these values are allowed).

    ALLOWED_HOSTS: str = "localhost,127.0.0.1"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()