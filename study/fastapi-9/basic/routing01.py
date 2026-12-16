# FastAPI : 라우팅
# 라우팅 : 요청(메서드 + 경로)별로 처리할 함수 등록

# 인터넷 브라우저에서 경로 입력 → 요청 GET방식(HTTP 메서드들 중)
# POST, PUT, DELETE 별도로 요청 (툴활용 / docs요청)

# fastapi-경로 기준 uvicorn basic.routing01:app --reload

from fastapi import FastAPI
app = FastAPI()

# list dict
# db 대용으로 변수로 활용
todo_list = [
    {"id":1, "item":"환경구축"},
    {"id":2, "item":"todos api 생성"},
]

# 1. 메서드별 데코레이터 @app.get   @app.post   @app.put    @app.delete @app.patch
@app.get("/")
def welcome() -> dict:
    return {"message":"todo app"}

# 2. HTTP 메서들중에서 GET방식 요청이 왔을때 작동하는 함수 등록
@app.get("/todo") #GET → 조회용도
def retrieve_todos() -> dict:
    return {"todos": todo_list }

# 3. 같은경로("/todo") 라도 HTTP 메서드라 다르면 구분이 됨
# 예시비유)
# GET → 엽서
# POST → 택배박스

@app.post("/todo") #POST → 생성/등록 용도 : POST요청시 요청 바디 JSON을 매개변수로 받음
def add_todo(todo: dict) -> dict:
    #todo: dict 매개변수 → HTTP Body에 담긴 JSON 포맷이 dict(딕셔너리) 형태로 들어옴
    print(todo)
    todo_list.append(todo)
    return {"message" : "Todo added 성공"}

# 4. 다른 메서드 등록
@app.put("/todo")
def update_todos(todo: dict) -> dict:
    return {"message" : "PUT 요청", "data":todo}

@app.delete("/todo")
def delete_todos() -> dict:
    return {"message" : "delete 요청"}

# 5. 여러 메서드를 한번에 등록
@app.api_route("/ping", methods=["GET", "POST"])
def ping() -> dict:
    return{"mesaage":"pong"}