'''
[FastAPI 퀴즈6 - todo CRUD 확장]

실행 : uvicorn quiz.quiz06:app --reload
todos 폴더의 todo CRUD 를 참고해서 한 파일로 만드세요.


문제1)
Todo 모델에 done(완료 여부, bool, 기본값 False) 필드를 추가하고
POST /todo, GET /todo, GET /todo/{todo_id} 를 만드세요.


문제2)
POST /todo 에서 이미 같은 id 가 있으면 추가하지 말고
{"message": "Todo with supplied ID already exists."} 를 응답하세요.


문제3)
GET /todo 에 쿼리 매개변수 done(생략 가능)을 추가해서
/todo?done=true 이면 완료된 것만, false 면 완료 안 된 것만 응답하세요.


문제4)
PATCH /todo/{todo_id}/done 요청이 오면 그 todo 의 done 값을 반대로 바꾸세요. (True ↔ False)
응답 : {"message": "Todo status changed.", "todo": 바뀐 todo}


문제5)
id 를 직접 입력하지 않아도 되는 POST /todo/auto 를 만드세요.
바디는 {"item": "..."} 만 받고, id 는 (현재 가장 큰 id + 1) 로 정해서 추가하세요. (목록이 비어있으면 1)
'''

'''
from typing import Optional

from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

todo_router = APIRouter()
todo_list: list[Todo] = []

app = FastAPI()
app.include_router(todo_router)

#TODO
'''

# 문제1)
# Todo 모델에 done(완료 여부, bool, 기본값 False) 필드를 추가하고
# POST /todo, GET /todo, GET /todo/{todo_id} 를 만드세요.
from typing import Optional

from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

class Todo(BaseModel): #todo 데이터 형식
    id: int
    item: str
    done: bool = False

todo_router = APIRouter() #Todo를 저장할 빈 목록
todo_list: list[Todo] = []

app = FastAPI() # FastAPI 앱
app.include_router(todo_router)

@todo_router.post("/todo") #새로운 Todo 등록
def create_todo(todo: Todo):
    todo_list.append(todo)
    return todo

@todo_router.get("/todo") #모든 Todo 조회
def read_todos():
    return todo_list

@todo_router.get("/todo/{todo_id}")
def read_todo(todo_id: int):
    for todo in todo_list:
        if todo.id == todo_id:
            return todo
    return {"message": "Todo do not found"}


# 문제2)
# POST /todo 에서 이미 같은 id 가 있으면 추가하지 말고
# {"message": "Todo with supplied ID already exists."} 를 응답하세요.
@todo_router.post("/todo") 
def create_todo(todo: Todo):

    for t in todo_list: #기존 Todo 목록에서 중복된 id 있는지 확인
        if t.id == todo.id:
            return{"message": "Todo with supplied ID already exists"}
    todo_list.append(todo)

    return todo


# 문제3)
# GET /todo 에 쿼리 매개변수 done(생략 가능)을 추가해서
# /todo?done=true 이면 완료된 것만, false 면 완료 안 된 것만 응답하세요.
@todo_router.get("/todo")
def read_todos(done: Optional[bool] = None):

    if done is None: #done을 입력하지 않았다면 모든 Todo 반환
        return todo_list
    result = []

    for todo in todo_list:
        if todo.done == done:
            result.append(todo)

    return result


# 문제4)
# PATCH /todo/{todo_id}/done 요청이 오면 그 todo 의 done 값을 반대로 바꾸세요. (True ↔ False)
# 응답 : {"message": "Todo status changed.", "todo": 바뀐 todo}
from typing import Optional

from fastapi import APIRouter, FastAPI
from pydantic import BaseModel

class Todo(BaseModel):
    id: int
    item: str
    done: bool = False

todo_router = APIRouter()
todo_list: list[Todo] = []

app = FastAPI()
app.include_router(todo_router)


@todo_router.patch("/todo/{todo_id}/done")
def change_todo_status(todo_id: int):

    for todo in todo_list: #Todo 목록 확인

        if todo.id == todo_id: #요청한 id와 같은 Todo찾기
            todo.done = not todo.done #done값 반대로

            return{ #변경된 todo 반환
                "message": "Todo status changed",
                "todo": "todo"
            }
    return{"message": "Todo not found"}

