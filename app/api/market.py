from fastapi import APIRouter

router = APIRouter()

@router.get("/quote/{symbol}")
def get_quote(symbol: str):
    return {"symbol": symbol, "price": 100.0}
