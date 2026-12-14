-- #퀴즈
-- 사전준비.
-- CREATE TABLE temp_professor
-- AS
-- SELECT * FROM professor;

-- 1. temp_professor 테이블에서 직급이 조교수(assistant professor) 인 교수들의 BONUS 를 200 만원으로 인상하세요.

-- 2. temp_professor 테이블에서 'Sharon Stone' 교수의 직급과 동일한 직급을 가진 교수들 중 현재 급여가 250 만원이 안 되는 교수들의 급여를 15% 인상하세요.

CREATE TABLE temp_professor
AS
SELECT * FROM professor;

SELECT * FROM temp_professor;

--문제1번
update temp_professor
set bonus = 200
where position  = 'assistant professor'

--문제2번
update temp_professor
set pay = pay * 1.15
where position = (select position
				  from temp_professor
				  where name = 'Sharon Stone')
and pay < 250;

------------------------------------------------

-- 사전준비.
-- CREATE TABLE temp_dept2
-- AS
-- SELECT * FROM dept2;

-- 1. temp_dept2 테이블에 아래와 같은 내용으로 새로운 부서정보를 입력하세요.
-- * 부서번호 : 9010
-- * 부서명 : temp_10
-- * 상위부서 : 1006
-- * 지역 : temp area

-- 2. temp_dept2 테이블에 아래와 같은 내용으로 특정컬럼에만 정보를 입력하세요
-- * 부서번호 : 9020
-- * 부서명 : temp_20
-- * 상위부서 : Business Department ( 1006 번 부서 )

-- 3. professor 테이블에서 profno 가 3000 번 이하의 교수들의 profno , name , pay, bonus 를 가져와서 새로운 new_professor 테이블을 생성하면서 데이터 한번에 넘겨지며 저장하는 쿼리를 쓰세요.

-- 4. new_professor 테이블에서 'Winona Ryder' 교수의 BONUS 를 100 만원으로 인상하세요.

CREATE TABLE temp_dept2
AS
SELECT * FROM dept2;

SELECT * FROM temp_dept2; --문제1,2번 확인

--문제1번
insert into temp_dept2
values ('9010', 'temp_10', '1006', 'temp area');

--문제2번
insert into temp_dept2 (dcode, dname, pdept)
values('9020', 'temp_20', '1006'); --1006_상위부서 : Business Department ( 1006 번 부서 )

--문제3번 
create table new_professor 
as
select profno, name, pay, bonus
from professor
where profno <= 3000;

select * from new_professor;

--문제4번
update new_professor 
set bonus = 100
where name = 'Winona Ryder';

select * from new_professor
where name = 'Winona Ryder';



