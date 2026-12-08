-- <조건>
-- emp테이블에는 사원번호(empno), 사원명(ename), 직무(job), 상사번호(mgr), 입사일(hiredate), 급여(sal), 커미션(comm), 부서번호 (deptno)가 있습니다.
-- dept 테이블에는 부서번호(deptno), 부서이름(dname), 부서위치(loc)가 있습니다.
-- salgrade테이블에는 급여등급(grade), 최소급여(losal), 최대급여(hisal)가 있습니다.

-- 문제1. 급여가 2000을 초과하는 사원의 사원명, 급여, 부서이름을 조회하세요.
select ename, sal, dname
from emp, dept 
where emp.deptno = dept.deptno
and sal > 2000;

-- 문제2. 급여가 1000이상 3000이하인 사원의 사원명, 급여, 급여등급을 조회하세요.
select ename, sal, grade
from emp, salgrade
where sal between 1000 and 3000
and sal between losal and hisal
order by sal asc;

-- 문제3. 입사일이 빠른 순으로 사원명, 입사일, 부서이름을 출력하세요.
select ename , hiredate, dname
from emp, dept 
where emp.deptno = dept.deptno
order by hiredate asc;

-- 문제4. 급여등급이 3 이상인 사원만 사원명, 부서이름, 급여, 급여등급을 급여기준 내림차순 정렬하세요.
select ename, dname, sal, grade
from emp, dept, salgrade
where emp .deptno = dept.deptno
and sal between losal and hisal
and grade >=3
order by sal desc;

-- 문제5. 각 부서별 평균급여보다 높은 사원만 사원명, 부서이름, 급여, 평균급여를 부서이름 오름차순, 급여 내림차순으로 정렬하세요.
select ename, dname, sal,
	(select avg(sal)
	from emp e2
	where e2.deptno = e1.deptno) as avg_sal
from emp e1, dept
where e1.deptno = dept.deptno
and sal > (select avg(sal)
	from emp e2
	where e2.deptno = e1. deptno)
order by dname asc, sal desc;
	
