from fastapi import HTTPException, Depends
from src.schemas.user.transfer import Transfer
from src.repository.user_repository import UserRepository


class BalanceService:
    def __init__(
        self,
        user_repository: UserRepository = Depends()
    ):
        self.user_repository = user_repository

    async def transfer_money(self, transfer: Transfer):
        if transfer.from_user_id == transfer.to_user_id:
            raise HTTPException(status_code=400, detail="From and to user are the same")

        result = await self.user_repository.update_balance(
            from_user_id=transfer.from_user_id,
            to_user_id=transfer.to_user_id,
            amount=transfer.amount
        )
        if result:
            return {"message": "Transfer successful"}
        else:
            raise HTTPException(status_code=400, detail="Transfer failed")
