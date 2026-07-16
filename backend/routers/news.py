from fastapi import APIRouter
from services.news_service import NewsService

router = APIRouter()

news_service = NewsService()


@router.get("/news/{company}")
def get_news(company: str):
    return news_service.get_news(company)