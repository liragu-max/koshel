from app.schemas import CreateWalletRequests
from app.service import wallets as wallet_service
from fastapi import APIRouter

router = APIRouter()

@router.get("/balance")
async def get_balance(wallet_name : str | None = None, wallets_service=None):
   return wallets_service.get_balance(wallet_name)

@router.post("/wallets")
async def create_wallet(wallet: CreateWalletRequests):
    return wallet_service.create_wallet(wallet)
