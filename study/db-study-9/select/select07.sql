복수행(다중행) 함수 (집계처리)_평균, 총합 등

count(대상)	갯수세기

select *
from emp;

select count(*) -- *는 전체갯수를 말함
from emp;

count(대상) 대상에 따라서 갯수가 계산(null 제외)
			* :전체, 기본키(primary key, pk - 중복x 유니크값, null이 아닌값 존재)


select 
	count(empno), 
	count(ename), 
	count(empno), 
	count(mgr), 
	count(comm)
from emp;


select 
	count(*)
from emp
where comm is not null;

select 
	count(*)
from emp
where comm is null;

-- student 4학년 학생 몇명?
select count(*)
from student
where grade = 4;

수치 집계
sum /avg(평균) / max / min / stddev(분산) / variance(표준편차)
/*
variance = 데이터가 얼마나 퍼져 있는지 제곱해서 계산한 값
stddev = 데이터가 평균에서 얼마나 떨어져 있는지 직관적으로 보여주는 값
*/

select
	empno, ename,
	count(*)
from emp;

--총 직원수, 전체급여 합계, 전체 성과금(comm) 합계
select 
	count(*), sum(sal), sum(comm)
from emp;

--10,20부서에 다니는 사람들만 총 직원수, 전체급여 합계
select 	
	count(*), sum(sal), '1020부서' --리터럴값(직접 입력 및 지정)
from emp
where deptno in (10,20);


select 
	count(height),
	count(studno),
	sum(height),
	avg(height),
	max(height),
	min(height),
	stddev(height), --표준편차
	variance(height), --분산
	avg(weight)
from student;

--
그룹화 group by

select ...
from ...
where ...
group by 컬럼대상을 지정(지정된 컬럼으로 그룹 지어서 계산)
	* group by에 지정한 컬럼 → select 조회로 사용 가능
having
order by ...

--학생들 학년별 평균키
select '1학년', avg(height)
from student
where grade = 1
union all
select '2학년', avg(height)
from student
where grade = 2
union all
select '3학년', avg(height)
from student
where grade = 3
union all
select '4학년', avg(height)
from student
where grade = 4;


select grade, avg(height)
from student
group by grade;

select grade, avg(height), count(*), avg(weight)
from student
group by grade
order by grade;

select 
	studno, count(*)
from student
group by studno;


--1,2,3학년만 학년별 평균키 학년기준 내림차순 정렬
select grade, avg(height)
from student
where grade in (1,2,3)
group by grade
--order by 1 desc;
order by grade desc;



emp
1) 급여가 2000 이상인 직원들 대상, 부서별 평균급여
2) 부서별 평균 급여가 2000 이상인 부서의 평균급여

1)
select 
	deptno, avg(sal)
from emp
where sal >= 2000
group by deptno;

2)
select
	deptno, avg(sal)
from emp
--where avg(sal) >= 2000 group by 및 집계함수 결과는 where에서 비교 불가능
group by deptno;
having avg(sal) >= 2000; -- group by집계 결과 → 조건 having절에서 가능


student
학생 학년평 평균 몸무게
평균 몸무게가 65키로 이상만
select
	grade, avg(weight)
from student
--where weight >= 65
group by grade
having avg(weight) >=65;



student
4학년을 제외하고 학생 학년평 평균 몸무게
평균 몸무게가 65키로 이상만
학년별 오름차순 정렬
select
	grade, avg(weight)
from student
where grade <> 4
group by grade
having avg(weight) >=65
order by grade;


select
	deptno, job, avg(sal)
from emp
group by deptno, job
order by job, deptno desc;

