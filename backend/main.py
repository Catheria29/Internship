from fastapi import FastAPI
from routers.stock import router
from routers import stock, news


app = FastAPI()

app.include_router(router)
app.include_router(stock.router)
app.include_router(news.router)

