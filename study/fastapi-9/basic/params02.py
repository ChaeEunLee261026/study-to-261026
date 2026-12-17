# 쿼리 매개변수

# 쿼리스트링 
# 경로 마지막에 ? 키=값&키=값

# 경로에{이름}이 없는 경우에 쿼리 매개변수로 인식
# GET방식으로 조회하는 경우 많이 사용

from typing import Annotated
from fastapi import FastAPI, Query

app = FastAPI()

todo_list = [
    {"id":1, "item":"공부하기", "done":True},
    {"id":2, "item":"밥먹기", "done":False},
    {"id":3, "item":"커피마시기", "done":False},
    {"id":4, "item":"낮잠자기", "done":False},
]

# 1. 쿼리 매개변수 : 기본값 없으면 필수
@app.get("/search")
def search(keyword : str) -> dict:
    result = [todo for todo in todo_list if keyword in todo["item"]]
    return{"keyword":keyword, "result":result}

# 2. 기본값이 존재하면 생략 가능
@app.get("/todo")
def retrieve_todos(skip: int = 0, limit:int = 10) -> dict:
    return{"todos": todo_list[skip: skip + limit]} #슬라이싱 하는 문법

# list[1:5]
# list[5:]
# todo_list[5: 5+10] -> [5:15]

# 3. 값이 있을때만 필터
@app.get("/filter")
def filter_todos(done: bool | None = None) -> dict:
    if done is None:
        return{"todos": todo_list}
    
    result = [todo for todo in todo_list if todo["done"] == done]
    return{"todos": result}

# 4. 경로 매개변수 + 쿼리 매개변수 같이 쓰기
@app.get("/todo/{todo_id}")
def get_todo(todo_id:int, detail:bool = False) -> dict:
    for todo in todo_list:
        if todo["id"] == todo_id:

            if detail:
                return{"item":todo}
            return{"item":todo["item"]}
        
    return{"item":"해당 ID깂이 없음"}

# 5. Query 검증 조건, 문서 설명
@app.get("/products")
def products(
    name:Annotated[str, Query(min_length=2, max_length=20, description="상품이름")],
    min_price:Annotated[int, Query(ge=0)] =0
  ) -> dict:
    return{"name":name, "min_price": min_price}

# 6. 같은 이름으로 여러개 받기 → list
@app.get("/tags")
def tags(tag:Annotated[list[str], Query()] = []) -> dict: #쿼리  매개변수로 받아오는 것으로 인식
# def tags(tag:list[list[str] = []) -> dict: #request body에 담겨져오는 매개변수로 인식 작동x
    return{"tags:tag"}

# 7. 매개변수 이름 지정
@app.get("/alias")
def alias(
    item_name: Annotated[str, Query(alias="item-name")],
    item: Annotated[str, Query(alias="abc")]
    ) -> dict:
    return{"item_name":item_name, "item":item}