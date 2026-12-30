from sqlmodel import Session, text
from models.users import User

USER_COLUMNS = " id, email, password "

def get_user_by_email(session:Session, email:str) -> User | None:

    row = session.exec(text(f" select {USER_COLUMNS} from users WHERE email = :eamil "),
            params={"email":email}).mappings().first()

    return User.model_validate(row) if row else None

# pk인 id 값 기반 단건 조회
def get_user(session:Session, user_id:int) -> User | None:

    row = session.exec(text(f" select {USER_COLUMNS} from users WHERE id = :user_id "),
            params={"email":email}).mappings().first()

    return User.model_validate(row) if row else None



# def create_users(session:Session, user:UserCreate):
def create_users(session:Session, email:str, password:str) -> User:
    session.exec(text(f"INSERT INTO users (email, password) VALUES (:email, :password) RETURNING {USER_COLUMNS}"),
                 params={"email":email, "password":password}).mappings().first()
    session.commit()
    user= User.model_validate(row)
    return user