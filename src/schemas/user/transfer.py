from pydantic import BaseModel


class Transfer(BaseModel):
    from_user_id: int
    to_user_id: int
    amount: float
