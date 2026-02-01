from fastapi import APIRouter

from modules.users.user_route import user_router

router = APIRouter()


router.include_router(user_router, prefix="/users")
