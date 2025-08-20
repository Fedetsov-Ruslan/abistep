from fastapi import Depends
from sqlalchemy.orm import Session
from src.db.database import get_db
from src.repository.user_repository import UserRepository
from src.services.user_service import UserService
from src.services.balance_service import BalanceService


def get_user_repository(db: Session = Depends(get_db)) -> UserRepository:
    return UserRepository(db)


def get_user_service(
    user_repository: UserRepository = Depends(get_user_repository),
) -> UserService:
    return UserService(user_repository)


def get_balance_service(
    user_repository: UserRepository = Depends(get_user_repository),
) -> BalanceService:
    return BalanceService(user_repository)
