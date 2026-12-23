from pydantic import BaseModel, Field, ConfigDict

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: int = Field(ge=0)
    stock: int = 0

model_config = ConfigDict(
    json_schema_extra={
        "examples": [
            {
                "id":1,
                "title": "파이썬 입문",
                "author": "홍길동",
                "price": 3000,
                "stock": 5
            }
        ]
    }
)

class BookUpdate(BaseModel):
    title: str
    author: str
    price: int = Field(ge=0)
    stock: int

# 문제 1번 생성

class BookOut(BaseModel): #추가
    id: int
    title: str
    author: str
    price: int

class BookList(BaseModel):
    books: list[BookOut]

class BookStats(BaseModel):
    count: int
    total_stock: int
    avg_price: float
    
