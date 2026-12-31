import uvicorn
from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from routes.users import user_router
from routes.events import event_router

from starlette.middleware.sessions import SessionMiddleware

from database.connection import settings

app = FastAPI()

# 세션 사용설졍 : requset.session 사용가능
# secret_key 서명용 비밀키(.env SESSION_SECRET_KEY)
# max_age 쿠키의 수명(1일 or 1주 등)
app.add_middleware(SessionMiddleware, secret_key=settings.SESSION_SECRET_KEY, max_age=60*60*2)


app.include_router(user_router, prefix="/user", tags=["User"])
# app.include_router(user_router)
app.include_router(event_router, prefix="/event", tags=["Event"])

# 하위 라우트 등록(routes 폴더 ...)

@app.get("/")
def home():
    return RedirectResponse(url="/event/")

# python main.py
# python으로 main.py 파일을 직접 실행 했을때
if __name__ == "__main__":
    uvicorn.run("main.app", host="127.0.0.1", port=8000, reload=True)

# uvicorn main:app --reload 서버실행 명령어

