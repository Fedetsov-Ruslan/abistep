from pydantic import BaseModel


class UserBase(BaseModel):
    name: str
    email: str


class UserCreate(UserBase):
    balance: float = 0


class User(UserBase):
    id: int
    balance: float
