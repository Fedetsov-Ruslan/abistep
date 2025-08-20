from fastapi import HTTPException, Depends
from src.repository.user_repository import UserRepository
from src.schemas.user.user import UserCreate
from src.schemas.user.response import UserResponse


class UserService:
    def __init__(
        self,
        user_repository: UserRepository = Depends()
    ):
        self.user_repository = user_repository

    async def create_user(self, user: UserCreate) -> UserResponse:
        db_user = await self.user_repository.get_user_by_email(
            email=user.email
        )
        if db_user:
            raise HTTPException(
                status_code=400, detail="Email already registered"
            )
        user = await self.user_repository.create_user(
            user=user
        )
        return UserResponse.model_validate(user)

    async def get_users(self) -> list[UserResponse]:
        users = await self.user_repository.get_users()
        return [UserResponse.model_validate(user) for user in users]
