-- emp2 dept2 테이블을 참고하여,
-- 'AL Pacino'와 "같은 지역"에서
-- 근무하는 직원들의 평균 연봉보다
-- 많이 받는 직원들의 사번, 이름, 부서번호, 부서이름, 근무지역, 급여 를 출력하세요.

select * from emp2;
select * from dept2;

select e.empno, e.name, e.deptno, 
       d.dname, d.area, to_char(e.pay, 'fm999,999,999')
from emp2 e, dept2 d
where e.deptno = d.dcode
and e.pay > (select avg(e2.pay)
			 from emp2 e2, dept2 d2
			 where e2.deptno = d2.dcode
			 and d2.area = (
				 select d3.area
				 from emp2 e3, dept2 d3
				 where e3.deptno = d3.dcode
				 and e3.name = 'AL Pacino')
)
order by e.deptno asc;