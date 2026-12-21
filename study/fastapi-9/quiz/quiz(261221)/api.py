from fastapi import FastAPI
from book import book_router

# FastAPI 앱 생성
app = FastAPI()

# 도서 API 연결
app.include_router(
    book_router,
    prefix="/api",
    tags=["도서"]
)
# 문제5번