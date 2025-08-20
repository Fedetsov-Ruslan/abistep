from typing import List
from fastapi import APIRouter, Depends
from src.schemas.user.user import UserCreate
from src.schemas.user.response import UserResponse
from src.services.user_service import UserService
from src.dependencies import get_user_service

router = APIRouter()


@router.post("/users", response_model=UserResponse)
async def create_user(
    user: UserCreate,
    user_service: UserService = Depends(get_user_service),
):
    return await user_service.create_user(user=user)


@router.get("/users", response_model=List[UserResponse])
async def read_users(
    user_service: UserService = Depends(get_user_service),
):
    return await user_service.get_users()
