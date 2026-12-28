'''
GET /event          전체조회
GET /event{id}      단건조회
POST /event/new     생성
DELETE /event/{id}  단건삭제
DELETE /event/      전체삭제
'''

from fastapi import APIRouter, HTTPException, status, Query
from models.events import Event, EventUpdate
from routes.users import users

event_router = APIRouter()

events:list[Event] = []

#response_model 지정
# → 응답타입 list[Event] 모델로 응답시 fastAPI가 json포맷 변환해서 반환
# @event_router.get("/") #기존코드
# def get_all_events() -> list[Event]:
#     return events

@event_router.get("/") #기존코드 수정
def get_all_events(
    location: str | None = None,
    limit: int = Query(default=10, ge=1, le=100) ) -> list[Event]:
    result = events
    if location is not None: #장소입력, 해당 장소 이벤트 검색
        result= [event for event in events
                 if event.location == location]
    return result[:limit]


@event_router.get("/search") #추가(/event/{id}` 보다 먼저 등록) /태그검색
def search_events(tag: str) -> list[Event]:
    result = []
    for event in events:
        if tag in event.tags:
            result.append(event)
    return result

# prefix="/event"
@event_router.get("/{id}")
def get_event(id:int) -> Event:
    for event in events:
        if event.id == id:
            return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다.")

# @event_router.post("/new", status_code=status.HTTP_201_CREATED) #기존코드
# def create_event(event: Event) -> dict:
#     events.append(event)
#     return{"message":"이벤트 등록 성공"}

# @event_router.post("/new", status_code=status.HTTP_201_CREATED) #기존코드 수정
# def create_event(event: Event) -> dict:
#     for e in events:
#         if e.id == event.id:
#             raise HTTPException(status_code=status.HTTP_409_CONFLICT,
#                                 detail="이미 존재하는 이벤트 입니다.")
#     events.append(event)
#     return{"message":"이벤트 등록 성공"}

@event_router.post("/new", status_code=status.HTTP_201_CREATED) #기존코드 수정2
def create_event(event: Event, email: str) -> dict:
    if email not in users: #회원존재 확인
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="존재하지 않는 회원입니다.")
    for e in events: #이벤트 id중복확인
        if e.id == event.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail="이미 존재하는 이벤트 입니다.")
    events.append(event) #전체이벤트 목록 추가
    if users[email].events is None: #해당회원 이벤트 추가
        users[email].events = []
    users[email].events.append(event)
    return{"message":"이벤트 등록 성공"}



@event_router.put("/{id}") #추가(Event update)
def update_event(id: int, body: EventUpdate) -> Event:
    for event in events:
        if event.id == id:
            update_data = body.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(event, key, value)
            return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다.")


@event_router.delete("/{id}")
def delete_event(id: int) -> dict:
    for event in events:
        if event.id == id:
            events.remove(event)
            return{"message":"이벤트 삭제 성공"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트가 존재하지 않습니다.")

@event_router.delete("/")
def delete_all_events() -> dict:
    events.clear()
    return{"message":"이벤트 전체 삭제 성공"}