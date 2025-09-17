from fastapi import APIRouter

router = APIRouter()

@router.post("/buy")
def buy_stock():
    return {"message": "Buy order placed"}

@router.post("/sell")
def sell_stock():
    return {"message": "Sell order placed"}
