--집합 연산자
조회 결과를 집합으로 연산

합집합 UNION 	(합치면서 중복제거)
	  UNION ALL (전체 다 합치기_중복제거 x)

교집합 INTERSECT

차집합 EXCEPT

*제약조건
1. 컬럼 갯수 동일
2. 컬럼 데이터 타입 동일
3. 컬럼명은 상관없음

--101번 학과 학생, 102번 학과 학생의 종합 정보 조회
select * 
from student
where deptno1 in (101,102);

select * 
from student
where deptno1 = 101
union all
select * 
from student
where deptno1 = 102;

--101번학과 * 102학과에서는 170넘는 학생만
select * 
from student
where deptno1 = 101
union all
select * 
from student
where deptno1 = 102 and height > 170;


select * 
from student
where deptno1 = 101 or(deptno1 = 102 and height > 170);


--101학과 다니는 학생
--101학과 재직중인 교수

select studno, name, deptno1 
from student
where deptno1 = 101
union all
select profno, name, deptno
from professor
where deptno = 101;


select studno 식별번호, name 이름, deptno1 학과
from student
where deptno1 = 101
union all
select profno, name, deptno
from professor
where deptno = 101
order by 3; --(숫자는 컬럼의 순서)
--order by 식별번호;
--order by 이름;


select studno 식별번호, name 이름, deptno1 학과, tel
from student
where deptno1 = 101
union all
select profno, name, deptno, null
--select profno, name, deptno, '연락처비공개'
--select profno, name, deptno, email
from professor
where deptno = 101;



--교집합
--주전공 101 부전공 201
select *
from student
where deptno1 = 101 and deptno2 = 201;


select *
from student
where deptno1 = 101
INTERSECT
select *
from student
where deptno2 = 201;


--차집합
select *
from student
where deptno1 = 101
except
select *
from student
where deptno2 = 201;
