select *
from emp2;

/*emp2 테이블을 기준으로 아래 정보를 출력
사원들 중에 70년대 생이면서 지역번호를 기준으로 서울(02), 경기도(031)에 거주하는
사원들의 정보를 아래와 같이 출력하시오.
사번, 이름, 생년월일, 취미, 급여(pay), 성과급(급여의 150%)
, 직원분류(단, 가족과 같은 직원이라서 family로 표기)  [※뒤쪽 문구를 family 로 변경]
,전화번호, 급여수준
(단, 급여수준은 아래와 같이 분류)
3500만 1원 ~ 4500만 : '하'
4500만 1원 ~ 6천만 : '중"
6000만 1원 이상 : '상'
그 외... : '화이팅'
*/

select
	empno 사번, name 이름, to_char(birthday, 'yy/mm/dd') as 생년월일,
	hobby 취미, pay 급여, 
	trunc(pay * 1.5) as 성과급,
	'Perment family' as 직원분류,
	tel,
	case
		when pay between 35000001 and 45000000 then '하'
		when pay between 45000001 and 60000000 then '중'
		when pay > 60000000 then '상'
		else '화이팅'
	end as 급여수준
from emp2
where extract(year from birthday) between 1970 and 1979 and (tel like '02)%' or tel like '031%');

-- =========================================================

select *
from emp;

select *
from panmae;

--1. emp 테이블에서 평균 급여가 2000 이상인 부서의 부서번호와 평균급여를 구하세요.
select
	deptno 부서번호, avg(sal) 평균급여
from emp
group by deptno
having avg(sal) >= 2000;

--2. panmae 테이블
--각 판매일자 별 총 판매한 수량과 총 판매한 금액을 출력하세요.
select 
	p_date 판매일자, sum(p_qty) 판매수량, sum(p_total) 판매금액
from panmae
group by p_date
order by p_date;

--3. panmae 테이블
--판매일자 기준으로 각 상품코드당 총 판매수량과 총 판매금액을 보여주세요.
--판매일자 기준으로 모든 상품의 판매수량과 판매금액의 소계를 출력하고,
--마지막에 전체 판매수량과 판매금액의 합계도 보여주세요.

select
	p_date 판매일자, p_code 상품코드, sum(p_qty) 판매수량, sum(p_total) 판매금액
from panmae
group by rollup (p_date, p_code)
order by p_date, p_code;