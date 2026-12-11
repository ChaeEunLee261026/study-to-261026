서브쿼리(sub-query) : 쿼리안에 쿼리가 들어감

select (쿼리 : 스칼라 서브쿼리)
from   (쿼리 : 인라인뷰)
where  (쿼리 : 서브쿼리)
;

select  * from emp;

--20번 부서사람들만 조회
select  * from emp;
where deptno = 20;

--사번이7844인 사원과 같은 부서 사람들 조회
select  * from emp
where deptno = 30;

select  * from emp
where deptno = (select deptno 
				from emp
				where empno = 7844);


select  * from emp2;
select  * from dept2;


--포항 사무실에서 일하는 직원 목록 조회
--join
select * 
from emp2 e, dept2 d
where e.deptno = d.dcode
and d.area = 'Pohang Main Office';


--서브쿼리
select * 
from emp2
where deptno in (select dcode 
				from dept2
				where area = 'Pohang Main Office');


--포항 사무실에서 일하는 직원 목록 조회 + 0001번 부서를 제외하고
select * 
from emp2
where deptno in (select dcode 
				from dept2
				where area = 'Pohang Main Office')
and deptno <> '0001';

OR

select * 
from emp2
where deptno in (select dcode 
				from dept2
				where area = 'Pohang Main Office'
				and dcode != '0001')

-------------------------

select * 
from emp2
where deptno in (select dcode 
				from dept2
				where area = 'Pohang Main Office'
				and dcode = deptno);

OR

select * 
from emp2
where exists (select dcode 
			  from dept2
		      where area = 'Pohang Main Office'
			  and dcode = deptno);



select * 
from emp2 e2
where exists (select dcode 
			  from dept2
		      where area = 'Pohang Main Office'
			  and dcode = e2.deptno);

-------------------------

student
select * from student;

--학번 9513 학생의 키보다 작은 학생들 조회
select height
from student
where studno = 9513;

select *
from student
where height < (select height
				from student
				where studno = 9513);


--2학년중 제일 많이 나가는 몸무게보다, 
--전체 학생들 중 몸무게가 더 많이 나가는 학생 목록 조회
select *
from student
where weight > (select max(weight) --제일 뚱뚱한2학년 몸무게
				from student
				where grade = 2);

select max(weight)
from student
where grade = 2;

-------------------------

any
all

--학년별 가장 큰 몸무게
select grade, max(weight)
from student
group by grade;

select *
from student
where weight < all (select max(weight)
					from student
					group by grade);

비교군 < any (58 81 83 82) 	< 83
비교군 < all (58 81 83 82)	< 58	
비교군 > any (58 81 83 82)	> 58
비교군 > all (58 81 83 82)	> 83

서브쿼리 결과
내부에 존재하는가 exists
단일행 비교 = < in 
다중행 비교 in, not in, >any all
다중컬럼 비교 (컬럼수에 맞춰서) = in ...

-------------------------

--각 학년별로 가장 큰 몸무게를 가진 학생들 조회
select*
from student
where weight in (select max(weight)
				 from student
				 group by grade);



select*
from student
where (grade, weight) in (select grade, max(weight)
				 		 from student
						 group by grade);

-------------------------

--emp2 기준 전체 평균급여보다 많이 받는 직원들 조회
select *
from emp2
where pay > (select avg(pay)
			from emp2);


--emp2 특정 사람의 포지션의 평균 급여
'al pacino' or 19960101

select position
from emp2
where empno = 19960101;
--where name = 'al pacino'

select round(avg(pay))
from emp2
where position = (select position
				 from emp2
			     where empno = 19960101);


--emp2기준, 각자 자기 자신의 직급(position)의 평균 급여보다 많이 받는 직원
select *
from emp2 A
where pay > (select round(avg(pay))
			from emp2 B
			where B.position = A.position)
			--where position = 각자 자신의 포지션;


select round(avg(pay))
		from emp2 B
		where B.position = 'section head'

--emp2기준 자신과 같은 고용형태(emp_type)의 평균 급여보다 적게 받는 직원 목록 조회
select * 
from emp2 A
where pay < (
			select avg(pay)
			from emp2 B
			where B.emp_type = A.emp_type
			);


-------------------------
--select절

사원이름 부서번호 부서이름
select * from emp2;
select * from dept2;

--join
select e.name, e.deptno, d.dname
from emp2 e, dept2 d
where e.deptno = d.dcode;


select e.name, e.deptno,(select dname
						 from dept2
					     where dcode = e.deptno)
from emp2 e;


select * 
from dept2
where dcode = '1004';


select * from panmae;
select * from product;


--날짜, 상품코드, 상품명
--join
select pm.p_date, pm.p_code, pd.p_name
from panmae pm, product pd
where pm.p_code = pd.p_code;

--subquery
select pm.p_date, pm.p_code,
		(select p_name
		from product
		where p_code = pm.p_code)
from panmae pm;

select p_name
from product
where p_code = 103;

-------------------------
--from절

select empno, ename, job, sal, comm 
from emp;

select *
from(
	select empno, ename, job --sal, comm은 from절에 속해있는 select결과를 테이블(뷰)로 간주
	from emp);


select 
	--empno, ename, 
	enum, emp_name,
	job
from(
	select --컬럼 별칭 설정시, 외부 조회시 별칭을 컬럼명으로 인식
		empno enum, 
		ename, 
		job 
	from emp);


select *
from(
	 select e.name, e.deptno, d.dname
	from emp2 e, dept2 d
	where e.deptno = d.dcode
);


--emp2기준 자신과 같은 고용형태(emp_type)의 평균 급여보다 적게 받는 직원 목록 조회
select emp_type, trunc(avg(pay)) avg_pay
from emp2
group by emp_type


--select a.name, a.pay, b.avg_pay 
select *
from
	emp2 a, (select emp_type, trunc(avg(pay)) avg_pay
			 from emp2
			group by emp_type) b
where a.emp_type = b.emp_type
and a.pay < b.avg_pay;

--emp2내 pay내 emp_type 평균급여
select name, pay, emp_type,(select avg(pay)
							from emp2
							where emp_type = a.emp_type)
from emp2 a;





