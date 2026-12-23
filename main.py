
from fastapi import FastAPI, HTTPException

from app.api.v1.wallets import router as wallet_router
from app.api.v1.operations import router as operations_router
app = FastAPI()


app.include_router(wallet_router)
app.include_router(operations_router)
