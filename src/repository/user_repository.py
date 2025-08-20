from fastapi import HTTPException
from sqlalchemy.orm import Session
from src.schemas.user.user import UserCreate
from src.db.models import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    async def get_user(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()

    async def get_user_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    async def get_users(self):
        return self.db.query(User).all()

    async def create_user(self, user: UserCreate):
        db_user = User(
            email=user.email,
            name=user.name,
            balance=user.balance
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    async def update_balance(
        self,
        from_user_id: int,
        to_user_id: int,
        amount: float
    ) -> bool:
        try:
            from_user = self.db.query(User).filter(User.id == from_user_id).with_for_update().one()
            if not from_user:
                raise HTTPException(status_code=404, detail="From user not found")

            to_user = self.db.query(User).filter(User.id == to_user_id).with_for_update().one()
            if not to_user:
                raise HTTPException(status_code=404, detail="To user not found")

            if from_user.balance < amount:
                raise HTTPException(status_code=400, detail="Insufficient funds")
            from_user.balance -= amount
            to_user.balance += amount
            self.db.commit()
            return True
        except Exception:
            self.db.rollback()
            return False
