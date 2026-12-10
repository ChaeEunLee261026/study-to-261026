-- 1. 학생 테이블 (student) 과 학과 테이블 (department) 테이블을 사용하여 
-- 학생이름, 1전공학과번호(deptno1) , 1전공 학과 이름을 출력하세요.
select * from student;
select * from department;

select s.name STU_NAME, s.deptno1 DEPTNO1, d.dname DEPT_NAME
from student s, department d
where s.deptno1 = d.deptno;

-- 2. emp2 테이블과 p_grade 테이블을 조회하여 현재 직급이 있는 사원의 이름과 직급, 현재 연봉,
-- 해당 직급의 연봉의 하한금액과 상한 금액을 아래 결과 화면과 같이 출력하세요.
select * from emp2;
select * from p_grade;

select e.name NAME, e.position POSITION, to_char(e.pay, 'fm999,999,999') PAY, 
	   to_char(p.s_pay, 'fm999,999,999') LOWPAY, to_char(p.e_pay, 'fm999,999,999') HIGHTPAY
from emp2 e, p_grade p
where e.position = p.position
and e.pay between p.s_pay and p.e_pay;
--to_char(함수명, 'fm999,999,999') : 천단위 구분표시

-- 3. Emp2 테이블과 p_grade 테이블을 조회하여
-- 사원들의 이름과 나이, 현재 직급 , 예상 직급 을 출력하세요.
-- 예상 직급은 나이로 계산하며 해당 나이가 받아야 하는 직급을 의미합니다.
-- 나이는 '2010-05-30'을 기준으로 하되 가능하면 trunc 로 소수점 이하는 절삭해서 계산하세요.
select * from emp2;
select * from p_grade;

select e.name NAME, 
	   trunc(extract(year from age(date '2010-05-30', e.birthday)))+1 한국나이,
	   e.position 현재직급, p.position 예상직급
from emp2 e, p_grade p
where trunc(extract(year from age(date '2010-05-30', e.birthday))) between p.s_age and p.e_age
order by e.birthday desc;

-- 4 . customer 테이블과 gift 테이블을 Join하여 고객이 자기 포인트보다 낮은 포인트의 상품 중 한가지를 선택할 수 있다고 할 때 
-- Notebook 을 선택할 수 있는 고객명과 포인트, 상품명을 출력하세요.
select * from customer;
select * from gift;

select c.gname GNAME, to_char(c.point, 'fm999,999,999') POINT, g.gname GNAME_1
from customer c, gift g
where c.point >= g.g_start
and g.gname = 'Notebook'
order by c.point desc;

-- 5. professor 테이블에서 교수의 번호, 교수이름, 입사일, 자신보다 입사일 빠른 사람 인원수를 출력하세요. 
-- 단 자신보다 입사일이 빠른 사람수를 오름차순으로 출력하세요.
select * from professor;

select p1.profno 교수번호, p1.name 교수이름, p1.hiredate 입사일, 
	   count (p2.profno) 입사일빠른수
from professor p1
left outer join professor p2
	on p2.hiredate < p1.hiredate
group by p1.profno, p1.name, p1.hiredate
order by count (p2.profno) asc;

-- 6. emp 테이블에서 사원번호,
-- 사원이름, 입사일, 자신보다 먼저 입사한 사람 인원수를 출력하세요. 
-- 단 자신보다 입사일이 빠른 사람수를 오름차순으로 출력하세요.
select * from emp;

select e1.empno 사원번호, e1.ename 사원이름, to_char(e1.hiredate, 'yy/mm/dd') 입사일,
	   count(e2.empno)입사일빠른수
from emp e1
left outer join emp e2
	on e2.hiredate < e1.hiredate
group by e1.empno, e1.ename, e1.hiredate
order by count(e2.empno) asc;
