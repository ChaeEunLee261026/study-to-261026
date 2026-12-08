/*select *
from professor;

select *
from emp; */

--1.Professor 테이블에서 201번 학과 교수들의 이름과 급여, bonus , 총 연봉을 아래와 같이 출력하세요. 
--단 총 연봉은 (pay*12+bonus) 로 계산하고 bonus 가 없는 교수는 0으로 계산하세요.
select name, pay, bonus, 
		(pay*12) + coalesce(bonus, 0) as 총연봉
from professor
where deptno = 201;

--2.아래 화면과 같이 emp 테이블에서 deptno 가 30 번인 사원들을 조회하여 
--comm 값이 있을 경우 'Exist' 을 출력하고 comm 값이 null 일 경우 'NULL' 을 출력하세요.
select empno, ename, deptno, comm, 
	case
		when comm is not null then 'Exist'
		when comm is null then 'NULL'
		end as comm상태
from emp
where deptno = 30;

-- ============================================

select *
from professor;

select *
from Student;

-- 1.professor 테이블에서 교수의 이름과 부서번호를 출력하고
--101 번 부서 중에서 이름이 "Audie Murphy" 교수에게 "BEST!" 라고 출력하고
--101번 부서 중에서 이름이 "Audie Murphy" 교수가 아닌 나머지에는 NULL 값을 출력하세요.
--만약 101 번 외 다른 학과에 "Audie Murphy" 교수가 있어도 "BEST!" 가 출력되면 안됩니다.
select name, deptno, 
	case 
		when deptno = 101 and name = 'Audie Murphy'then 'BEST'
	end as 비고
from professor;

--2.professor 테이블에서 교수의 이름과 부서번호를 출력하고 101 번 부서 중에서 이름이 "Audie Murphy" 교수에게
--비고란에 “BEST!”라고 출력하고 101번 학과의 "Audie Murphy" 교수 외에는 비고란에
--“GOOD!”을 출력하고 101번 교수가 아닐 경우는 비고란이 공란이 되도록 출력하세요.
select name, deptno, 
	case 
		when deptno = 101 and name = 'Audie Murphy' then 'BEST'
		when deptno = 101 then 'GOOD'
	end as 비고
from professor;

--3.professor 테이블에서 교수의 이름과 부서번호를 출력하고 101 번 부서 중에서
--이름이 "Audie Murphy" 교수에게 비고란에 “BEST!” 이라고 출력하고
--101번 학과의 "Audie Murphy" 교수 외에는 비고란에 “GOOD!”을 출력하고
--101번 교수가 아닐 경우는 비고란에 "N/A" 을 출력하세요.
select name, deptno, 
	case
		when deptno = 101 and name = 'Audie Murphy' then 'BEST'
		when deptno = 101 then 'GOOD'
		else 'N/A'
	end as 비고
from professor;	

--4.Student 테이블을 사용하여 제 1 전공 (deptno1) 이 101 번인 학과 학생들의 이름과 주민번호, 성별을 출력하되 
--성별은 주민번호(jumin) 컬럼을 이용하여 7번째 숫자가 1일 경우 '남자' , 2일 경우 '여자' 로 출력하세요.
select name, jumin,
	case 
		when substr(jumin, 7, 1) = '1' then '남자'
		when substr(jumin, 7, 1) = '2' then '여자'
	end as 성별
from student
where student.deptno1 = 101;

--5.Student 테이블에서 1 전공이 (deptno1) 101번인 학생의 이름과 연락처와 지역을 출력하세요. 
--단,지역번호가 02 는 "SEOUL" , 031 은 "GYEONGGI" , 051 은 "BUSAN" , 052 는 "ULSAN" , 055 는 "GYEONGNAM"입니다.
select name, tel, 
	case
		--when substr(tel, 1, 2) = '02' then 'SEOUL'
		when substr(tel, 1, 3) = '02)' then 'SEOUL'
		when substr(tel, 1, 3) = '031' then 'GYEONGGI'
		when substr(tel, 1, 3) = '051' then 'BUSAN'
		when substr(tel, 1, 3) = '052' then 'ULSAN'
		when substr(tel, 1, 3) = '055' then 'GYEONGNAM'
		else 'unkown'
	end as 지역
from student 
where student.deptno1 = 101;
		
