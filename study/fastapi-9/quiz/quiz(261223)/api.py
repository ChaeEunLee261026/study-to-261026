from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse #추가

from book import book_router, OutOfStockError

# FastAPI 앱 생성
app = FastAPI()

#추가
@app.exception_handler(OutOfStockError)
async def out_of_stock_handler(
    request: Request,
    exc: OutOfStockError
):
    return JSONResponse(
        status_code=409,
        content={
            "error": "OUT_OF_STOCK",
            "title": exc.title,
            "stock": exc.stock
        }
    )
# 재고부족 예외

# 도서 API 연결
app.include_router(
    book_router,
    prefix="/api",
    tags=["도서"]
)
# 문제5번