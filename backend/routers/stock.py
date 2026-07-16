from fastapi import APIRouter
from services.stock_service import StockService

router = APIRouter()

stock_service = StockService()


@router.get("/stock/{ticker}")
def get_stock(ticker: str):
    data = stock_service.get_stock_data(ticker)

    return data.to_dict(orient="records")

# def get_stock(ticker: str):
#     return {
#         "ticker": ticker,
#         "message": "Hello"
#     }