/*select *
from student;

select *
from professor; 

-- 학생 student / 교수 professor */

--1. 학생들 중에 키가 160~175인 학생들의 학번/이름/아이디 와
-- 교수들 중에 101/102/103/201 학과에 속하면서 보너스를 받지 않는 교수들의
-- 교수번호/이름/아이디 를 모두 취합해서 한번에 보여주시오.
select studno 번호, name 이름, id 아이디
from student
where height between 160 and 175
union
select profno, name, id 
from professor
where deptno in(101,102,103,201)
and bonus is null;

--2.학생들의 이름, 아이디, 주민번호를 아래와 같은 형태로 정리해서 보여주시오.
select name, id,
	substring(jumin,1,6) || '-' ||
	substring(jumin, 7,7) as jumin 
from student;

-- ============================================

select *
from emp;

select *
from Student;

--1.emp 테이블에서 20 번 부서에 소속된 직원들의 이름과 3-4 번째 
--글자만 '-' 으로 변경해서 출력하세요 .
select substring (ename, 1,2) || '-' ||
		substring (ename, 5) as ename
from emp 
where deptno = 20;

--2.Student 테이블에서 1전공(deptno1)이 101 번인 학생들의 이름과
--주민등록번호를 출력하되 주민등록번호의 뒤 7자리는 ‘-’ 과 '/' 로 표시되게
--출력하세요.
select name,
	substring(jumin, 1,6) || '-' ||
	substring(jumin, 7,2) || '-' ||
	substring(jumin, 9,5) as jumin
from student 
where deptno1 = 101;

--3,Student 테이블에서 아래 그림과 같이 1 전공이 102 번인 학생들의 이름과 전화번호, 
--전화번호에서 국번 부분만 ‘*’ 처리하여 출력하세요.
--단 모든 국번은 3자리로 간주합니다.

--Option 응용) 가운데 자리 숫자의 자리수에 맞춰서 *로 바꾸기
  --3자리 -> ***
  --4자리 -> ****
 select name,
 	substring(tel, 1,4) || '***' ||
	 substring(tel, 8) as tel
from student 
where deptno1 = 102;

--4.Student 테이블에서 아래와 같이 deptno1 이
--101 번인 학과 학생들의 이름과 전화번호와 전화번호에서
--지역번호와 국번을 제외한 나머지 번호(끝 4자리 번호)를 * 로 표시해서 출력하세요.
select name,
	substring(tel, 1,8) || '****' as tel
from student
where deptno1 = 101;

-- ============================================

select *
from emp;

select *
from Student;

--1.Student 테이블의 birthday 컬럼을 사용하여 생일이 1월인 학생의 이름과 birthday 를 출력하세요.
select name, birthday
from student
where extract(month from birthday) = 1;

--2.emp 테이블의 hiredate 컬럼을 사용하여 입사일이 1,2,3 월인 사람들의 사번과 이름, 입사일을 출력하세요.
select empno, ename, hiredate
from emp
where extract(month from hiredate) in(1,2,3);


-- ============================================(마지막)

select *
from emp;

--1.emp 테이블을 조회하여 이름이 'ALLEN' 인 사원의 사번과 이름과 연봉을출력하세요. 
--단 연봉은 (sal * 12)+comm 로 계산하고 천 단위 구분기호로 표시하세요
select empno 사번, ename 이름,
	to_char ((sal*12) + comm, 'fm999,999,999') as 연봉
from emp
where ename = 'ALLEN';

--2. emp 테이블을 조회하여 comm 값을 가지고 있는 사람들의 empno , ename , hiredate,
--총연봉,15% 인상 후 연봉을 아래 화면처럼 출력하세요.
--단 총연봉은 (sal*12)+comm 으로 계산하고 아래 화면에서는 SAL 로 출력되었으며
--15% 인상한 값은 총연봉의 15% 인상 값입니다.
select empno 사번, ename 이름, hiredate 입사일,
	(sal * 12) + comm as 총연봉,
	((sal * 12) +comm) * 1.15 as 인상후연봉
from emp
where comm is not null;
