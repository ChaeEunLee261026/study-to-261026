from fastapi import APIRouter, HTTPException, status
from models.users import User, UserSignIn, UserOut
from models.events import Event

user_router = APIRouter()
# user_router = APIRouter(prefix="/user", tags=["User"])

users = {}  #{email:User}

@user_router.post("/signup") #회원가입
def signup_new_user(data: User) -> dict:
    # 동일 사용자가 존재하면 중복x
    if data.email in users:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 가입된 이메일입니다.")
    users[data.email] = data    #email(key) = User(data)
    return{"message":"가입성공"}


@user_router.post("/signin") #로그인
def signin_user(user: UserSignIn) -> dict:
    # 이메일 존재여부
    if user.email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="존재하지 않는 사용자입니다.")
    # 비밀번호 일치여부
    # db역할 users → User → password == 요청정보 user → password
    if users[user.email].password != user.password:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                            detail="잘못된 로그인 정보입니다.")
    return{"message":"로그인 성공"}


@user_router.get("/") #추가
def get_all_users() -> list[UserOut]:
    return list(users.values())  #users.values() 딕셔너리 안에 저장된 회원 정보만 가져오기

@user_router.get("/{email}/events") #추가
def get_user_events(email: str) -> list[Event]:
    if email not in users #회원존재 확인
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="존재하지 않는 회원입니다.")
    return users[email].events or []
