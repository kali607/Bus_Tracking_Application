from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from app.core.dependencies import (
    get_current_user
)

from app.modules.users.schemas import (
    UserResponse
)


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get(
    "/me",
    response_model=UserResponse
)
async def get_me(
    current_user = Depends(get_current_user)
):

    return current_user

@router.get("/crash")
async def crash():

    raise Exception(
        "Testing Exception Middleware"
    )

@router.get("/not-found")
async def test():

    raise HTTPException(
        status_code=404,
        detail="User not found"
    )


@router.get("/large-data")
async def large_data():

    return {
        "data": "A" * 5000
    }