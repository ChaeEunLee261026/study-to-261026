--서브쿼리2

행번호 : row_number() over()
행번호 : row_number() over(order by 기준)

select 
	row_number() over(),
	studno,
	name
from student
where row_number < 5;

select 
	row_number() over(order by height) row_number,
	studno,
	name
	height
from student
limit 5 offset 10; --limit 5개 제한, offset 5개 건너뛰기
--where row_number <=5 ;

--페이징 공식 limit 한페이지에 보여줄 갯수 offset(페이지번호 -1) * 한 페이지에 보여줄 갯수


--학생들 → 3명씩 한팀 → 팀별로 조회
select *
from(
	select 
		row_number() over() row_number,
		ceil(row_number() over() / 3.0) team,
		studno,
		name
		height
	from student
)
where team = 3;


--group by 집계 + subquery

부서별로 최대 급여
이름, 급여, 부서, 부서별 최대급여

select ename, sal, deptno, max(sal) --ename, sal 집계기준도 아니고 집계결과+일반컬럼 같이 조회x
from emp
group by deptno, ename;


select deptno, max(sal)
from emp
group by deptno

이름, 급여, 부서, 부서별 최대급여

select a.ename, a.sal, a.deptno, b.max_sal
from emp a, (select deptno, max(sal) max_sal
			from emp
			group by deptno) b
where a.deptno = b.deptno 


select a.ename, a.sal, a.deptno, (select max(sal)
								  from emp b
								  where b.deptno = a.deptno) as "max_sal"
from emp a;

부서번호, 부서이름, 부서별 최대급여
select * from emp;
select * from dept;

select deptno, max(sal)
from emp
group by deptno;

--join
select a.deptno, a.dname, b.max
from dept a, (select deptno, max(sal) 
			  from emp
			  group by deptno) b
where a.deptno = b.deptno;

--subquery
select deptno, max(sal) max_sal, (select dname from dept where deptno = e.deptno)
 	from emp
	group by deptno


select deptno, dname, max(sal)
from(
	select e.deptno, d.dname, e.sal
	from emp e, dept d
	where e.deptno = d.deptno
)
group by deptno, dname



			  
