# 서버 ↔ DB : member 테이블에 SQL 을 실행하는 함수 모음
#   라우트는 이 함수들만 부르고, SQL 은 여기에만 둔다
#   참고 예시 : book-web/repositories/books.py

from sqlmodel import Session, text

from models.members import Member, MemberForm

MEMBER_COLUMNS = " id, name, email, phone "


# [조건1] 전체 조회 : 여러 행 → .mappings().all() → Member 리스트
def get_members(session: Session) -> list[Member]:
    rows = session.exec(text(f"SELECT {MEMBER_COLUMNS} FROM member ORDER BY id")).mappings().all()
    return [Member.model_validate(row) for row in rows]


# TODO [조건2] 단건 조회
#   def get_member(session: Session, member_id: int) -> Member | None:
#   - SELECT ... WHERE id = :id  → .mappings().first()
#   - 없으면 None 을 돌려주기
def get_member(session: Session, member_id: int) -> Member | None:
    row = session.exec(text(f"SELECT {MEMBER_COLUMNS} FROM member WHERE id = :id"), {"id":member_id}).mappings().first()
    if row is None:
        return None
    return Member.model_validate(row)


# TODO [조건3] 추가
#   def create_member(session: Session, form: MemberForm) -> Member:
#   - INSERT ... RETURNING  → 새로 만들어진 회원(id 포함) 받기
#   - session.commit() 잊지 말기
def create_member(session: Session, form: MemberForm) -> Member:
    row = session.execute(text("""
                        INSERT INTO member (name, email, phone)
                        VALUES(:name, :email, :phone)
                        RETURNING id, name, email, phone"""),
                        {"name": form.name, "email": str(form.email), "phone": form.phone}).mappings().one()
    session.commit()
    return Member.model_validate(row)


# TODO [조건4] 수정
#   def update_member(session: Session, member_id: int, form: MemberForm) -> Member | None:
#   - UPDATE ... WHERE id = :id RETURNING ...  → 없는 id 면 None
#   - session.commit()
def update_member(session: Session, member_id: int, form: MemberForm) -> Member | None:
    row = session.exec(text("""
                        UPDATE member
                        SET name = :name,
                            email = :email,
                            phone = :phone
                        WHERE id = :id
                        RETURNING id, name, email, phone"""), {"id": member_id, "name": form.name, "email": str(form.email), "phone": form.phone}).mappings().first()
    if row is None:
        return None
    session.commit()
    return Member.model_validate(row)


# TODO [조건5] 삭제
#   def delete_member(session: Session, member_id: int) -> bool:
#   - DELETE ... WHERE id = :id  → result.rowcount 로 삭제됐는지 확인
#   - session.commit()
def delete_member(session: Session, member_id: int) -> bool:
    result = session.exec(text("DELETE FROM member WHERE id = :id"), {"id": member_id})
    session.commit()
    return result.rowcount > 0