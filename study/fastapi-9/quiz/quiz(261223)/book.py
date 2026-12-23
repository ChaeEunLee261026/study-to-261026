from fastapi import APIRouter, Query, HTTPException
from model import Book, BookUpdate, BookOut, BookList, BookStats

book_router = APIRouter()

books = []

#추가
class OutOfStockError(Exception):
    def __init__(self, title, stock):
        self.title = title
        self.stock = stock
#책 재고부족 

@book_router.post("/books", status_code=201)
def create_book(book: Book):
    for b in books:
        if b["id"] == book.id:
            raise HTTPException(
                status_code=409,
                detail="이미 존재하는 도서"
            )

    books.append(book)

    return{"message": "도서 추가 완료", "book":book}
# 문제2번_도서 추가(POST)

@book_router.get("/books", response_model=BookList)
def get_books(author: str = None):
    if author:
        result = []

        for b in books:
            if b["author"] == author:
                result.append(b)

        return{"books":result}
    
    return{"books":books}
# 문제2번_도서 전체 조회(GET)

@book_router.get("/books/search")
def search_books(keyword: str = Query(min_length=1)):
    result = []

    for b in books:
        if keyword in b["title"]:
            result.append(b)

    return result
# 문제3번_도서 제목 검색 /  /books/{book_id} 보다 먼저 등록
# 그렇지 않으면 search가 book_id로 인식될 수 있기 때문


@book_router.get("/books/{book_id}")
def get_book(book_id: int):
    for b in books:
        if b["id"] == book_id:
            return b
    return{"message": "해당 도서를 찾을 수 없음"}
# 문제2번_단건 조회(GET)

@book_router.put("/books/{book_id}")
def update_book(book_id: int, book: BookUpdate):
    for b in books:
        if b["id"] == book_id:
            b["title"] = book.title
            b["author"] = book.author
            b["price"] = book.price
            b["stock"] = book.stock

            return{"message": "도서 수정 완료", "book":b}

    return{"message": "해당 도서를 찾을 수 없음"}
# 문제2번_수정(PUT)

@book_router.delete("/books/{book_id}")
def delete_book(book_id: int):
    for b in books:
        if b["id"] == book_id:
            books.remove(b)
            return{"message": "도서 삭제 완료"}

    return{"message": "해당 도서를 찾을 수 없음"}
# 문제2번_삭제(DELETE)

# CRUD
# C (Create) : 생성
# R (Read) : 조회
# U (Update) : 수정
# D (Delete) : 삭제

@book_router.get("/books/stats")
def get_book_stats():
    count = len(books)

    total_stock = 0
    total_price = 0

    for b in books:
        total_stock += b["stock"]
        total_price += b["price"]

    if count == 0:
        avg_price = 0
    else:
        avg_price = total_price / count

    return{
        "count": count,
        "total_stock": total_stock,
        "avg_price": float(avg_price)
    }
# 문제4번_도서 통계

#추가
@book_router.post("/books/{book_id}/order")
def order_book(
    book_id: int,
    quantity: int = Query(gt=0)
):
    book = find_book(book_id)

    if book.stock < quantity:
        raise OutOfStockError(
            title=book.title,
            stock=book.stock
        )

    book.stock -= quantity

    return{"massage":"주문 완료", "stock":book.stock}
# 도서 주문 및 재고 차감