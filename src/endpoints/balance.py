from fastapi import APIRouter, Depends
from src.schemas.user.transfer import Transfer
from src.services.balance_service import BalanceService
from src.dependencies import get_balance_service

router = APIRouter()


@router.post("/transfer")
async def transfer_money(
    transfer: Transfer,
    balance_service: BalanceService = Depends(get_balance_service),
):
    return await balance_service.transfer_money(transfer=transfer)
