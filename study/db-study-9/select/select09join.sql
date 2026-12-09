RDBMS Postgresql
-- 
join 조인
→ join 조인 기준 → 해당 기준을 연결하여 여러 테이블 데이터를 합쳐서 조회

select * 
from emp;

select * 
from dept;

select * 
from emp e, dept d
where --join 기준 조건
	e.deptno = d.deptno;  --별칭으로 조건 같이 걸어주기


select e.empno, e.ename, e.sal, d.deptno, d.dname, d.loc
from emp e, dept d
where e.deptno = d.deptno;
--위 아래 동일 출력값
select e.empno, e.ename, e.sal, d.deptno, d.dname, d.loc
from emp e inner join dept d
on e.deptno = d.deptno;



--emp dept조인 + 부서번호가 20,30번 부서만 조회
select e.empno, e.ename, e.sal, d.deptno, d.dname, d.loc
from emp e inner join dept d
on e.deptno = d.deptno --조인조건
and e.deptno in (20,30);

select e.empno, e.ename, e.sal, d.deptno, d.dname, d.loc
from emp e inner join dept d
on e.deptno = d.deptno
where e.deptno in (20,30);

--
select *
from emp e, dept d
-- 조인조건 없음 → 카티션 곱으로 봄

select * from student;
select * from professor;

select s.name 학생명 p.name 교수명, s.studno, p.profo
from student s, professor p
where s.profno = p.profno;

select s.name 학생명 p.name 교수명, s.studno, p.profo
from student s inner join professor p
on s.profno = p.profno;


--
inner join vs outer join

select s.name 학생명 p.name 교수명, s.studno, p.profo
from student s, professor p
where s.profno = p.profno;

select count(*)
from student s, professor p
where s.profno = p.profno;

select count(*) from student;
select count(*) from professor;

select * from student;

-- 
inner join : 조인 기준에 따라서 합침(profno같은가?) → profno null 이면 합침 불가 → 제외
(*inner join시 null은 제외)

outer join : 합치는 기준이 null인 데이터(행)도 그대로 보존해서 합침

select * 
--from student s left outer join profesoor p
from professor p left outer join student s
on s.profno = p.profno;

--join결과 갯수
select count(*) from student;
select count(*) from professor;

--inner
select count(*)
from student s, professor p
where s.profno = p.profno;

--outer
select count(*)
from student s left outer join professor p
on s.profno = p.profno;

select count(*)
from professor p left outer join student s
on s.profno = p.profno;
--교수는 16명 → 지도학생이 없는(null) 보존 + 조인조건에 맞춰서 교수 데이터가 복제되면서 조인

select *
from professor p left outer join student s
on s.profno = p.profno
order by p.profno;


--지도학생이 없는 교수의 수는?
select count(*)
--select *
from professor p left outer join student s
on s.profno = p.profno
where s.studno is null
--order by p.profno;


--
full outer join : 양쪽 모두 유지

select *
from professor p left outer join student s
on s.profno = p.profno

	