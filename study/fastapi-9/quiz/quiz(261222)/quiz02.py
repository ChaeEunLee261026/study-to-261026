# #퀴즈
# [FastAPI 퀴즈9 - 오류 처리]

# 실행 : uvicorn quiz.quiz9:app --reload
# 간단한 은행 계좌 API 를 만듭니다. accounts 딕셔너리를 사용하세요.

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel
app = FastAPI()

# 문제1)
# GET /accounts/{owner} : 잔액을 응답하세요. {"owner": "hong", "balance": 10000}
# 없는 계좌면 HTTPException 으로 404, detail "계좌가 없습니다"
account = { #계좌정보
    "hong":{
     "owner": "hong",
     "balance": 10000
    }
}

@app.get("/accounts/{owner}") #계좌잔액 조회
def get_account(owner: str) -> dict:

    # if owner != account["owner"]:
    if owner not in accounts:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="계좌가 없음"
        )
    
    # return account
    return accounts[owner]

# 문제2)
# POST /accounts : 바디 {"owner": "lee", "balance": 0} 로 계좌를 만드세요. 성공하면 201.
# 이미 있는 owner 면 409, detail "이미 있는 계좌입니다"
@app.post("/accounts", status_code=status.HTTP_201_CREATED)
def create_account(account: dict) -> dict:

    owner = account["owner"]

    if owner in accounts:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="이미 있는 계좌"
        )

    account[owner] = account

    return account

# 문제3)
# POST /accounts/{owner}/withdraw?amount=5000 : 출금하세요.
#   - amount 가 0 이하이면 400, detail "출금액은 0보다 커야 합니다"
#   - 잔액보다 많으면 사용자 정의 예외 InsufficientBalanceError 를 raise 하고,
#     예외 처리기에서 400 상태 코드와
#     {"error": "INSUFFICIENT_BALANCE", "balance": 현재잔액, "requested": 요청금액} 으로 응답하세요.
class InsufficientBalanceError(Exception): #잔액부족 예외 처리
    def __int__(self, balance: int, requested: int):
        self.balance = balance
        self.requested = requested

@app.exception_handler(InsufficientBalanceError)
async def insufficient_balance_handler(request, exc: InsufficientBalanceError):

    return JSONResponse(
        status_code=400,
        content={
            "error": "INSUFFICENT_BALANCE",
            "balance": exc.balance,
            "requested": exc.requested
        }
    )

def withdraw(owner: str, amount: int):
    if amount <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="출금액은 0보다 커야함"
        )

    balance = accounts[owner]["balance"]

    if amount > balance:
        raise InsufficientBalanceError(balance, amount)

    account[owner]["balance"] -= amount

    return{
        "owner": owner,
        "balance": accounts[owner]["balance"]
    }

@app.post("/accounts/{owner}/withdraw")
def withdraw_acoount(owner: str, amount: int):

    if owner not in accounts:
        raise HTTPException(
            status_code=404,
            detail="계좌 없음"
        )

    return withdraw(owner, account)

# 문제4)
# POST /transfer : 바디 {"sender": "hong", "receiver": "kim", "amount": 3000} 로 이체하세요.
# 보내는 사람/받는 사람이 없으면 404, 잔액이 부족하면 문제3 의 예외를 그대로 사용하세요.
# (출금 로직을 함수 withdraw(owner, amount) 로 만들어 문제3, 4 에서 같이 쓰세요)
class TransferRequest(BaseModel):
    sender: str
    receiver: str
    amount: int

@app.post("/transfer")
def transfer(data: TransferRequest) -> dict:

    sender = data.sender
    receiver = data.receiver
    amount = data.amount

    # 보내는 사람 계좌 확인
    if sender not in accounts:
        raise HTTPException(
            status_code=404,
            detail="보내는 사람의 계좌가 없습니다"
        )

    # 받는 사람 계좌 확인
    if receiver not in accounts:
        raise HTTPException(
            status_code=404,
            detail="받는 사람의 계좌가 없습니다"
        )

    # 보내는 사람 계좌에서 출금
    withdraw(sender, amount)

    # 받는 사람 계좌에 입금
    accounts[receiver]["balance"] += amount

    return {
        "message": "이체 성공",
        "sender": sender,
        "receiver": receiver,
        "amount": amount,
        "sender_balance": accounts[sender]["balance"],
        "receiver_balance": accounts[receiver]["balance"]
    }

