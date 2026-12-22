# #퀴즈
# [FastAPI 퀴즈8 - 응답 모델]

# 실행 : uvicorn quiz.quiz08:app --reload
# 회원 정보에는 비밀번호가 들어있지만, 응답에는 절대 비밀번호가 나가면 안 됩니다.

from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel

app = FastAPI()

# 문제1)
# 모델 3개를 만드세요.
#   - UserIn  : username(str), password(str), email(str), nickname(str, 생략 가능)  → 가입 요청 바디
#   - UserOut : username, email, nickname                                         → 응답 모델
#   - UserList: users(UserOut 리스트)
class UserIn(BaseModel):
    username: str
    password: str
    email: str
    nickname: str | None = None #문자 or 생략가능

class UserOut(BaseModel):
    username: str
    email: str
    nickname: str | None = None

class UserList(BaseModel):
    users: list[UserOut]

# 문제2)
# POST /users : UserIn 으로 받아서 users 리스트에 저장하고,
# 상태 코드 201 로 저장한 회원을 응답하세요. 응답 모델은 UserOut (password 가 빠지는지 확인)
users = []

@app.post("/users", response_model=UserOut,
          status_code=status.HTTP_201_CREATED)
def create_user(user: UserIn) -> UserOut:

    users.append(user)
    return user

# 문제3)
# GET /users : 전체 회원을 UserList 응답 모델로 응답하세요.
@app.get("/users", response_model=UserList)
def get_users() -> UserList:
    return{"users": users}

# 문제4)
# GET /users/{username} : 회원 한 명을 UserOut 으로 응답하세요.
# nickname 을 넣지 않은 회원은 응답에 nickname 이 아예 나오지 않게 하세요. (response_model_exclude_unset)
@app.get("/users/{username}",
         response_model=UserOut,
         response_model_exclude_unset=True)
def get_user(username: str) -> UserOut:

    for user in users:
        if user.username == username:
            return user

    # return none 

    raise HTTPException(
        status_code = 404,
        detail="회원을 찾을 수 없음"
    )

# 문제5)
# GET /users/{username}/summary : 반환 타입 표기(-> 모델) 방식으로
# {"username": ..., "email_domain": "example.com"} 모양의 UserSummary 모델을 응답하세요.
class UserSummary(BaseModel):
    username: str
    email_domain: str

@app.get("/users/{username}/summary")
def get_user_summary(username: str) -> UserSummary:

    for user in users:
        if user.username == username:

            email_domain = user.email.split("@")[1]

            return UserSummary(
                username=user.username,
                email_domain=email_domain
            )

    raise HTTPException(status_code=404,
                        detail="회원을 찾을 수 없음")