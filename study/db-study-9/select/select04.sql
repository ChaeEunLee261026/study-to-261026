--DB 함수
--단일행 함수, 복수행 함수


--단일행 함수 : 행 하나에 적용해서, 행마다 결과가 나오는 함수(문자, 숫자, 날짜, 형변환)

select initcap('abc');

select ename, initcap(ename) from emp;

select name, lower(name), upper(name) from student;

select name, length(name) from student;

select length('abcd'), octet_length('abcd'),	--사이즈 몇바이트
	   length('한글'), octet_length('한글');		--한글은 한글자에 3바이트


--emp 직원이름이 5글자 이상한 직원들은?
select * 
from emp
where length(ename) >=5;

select '아침'||'점심',
	concat('아침', '점심');


-- 	   substr(대상값|컬럼, 시작지점(1~), 자릿수)
select substr('abcdefg', 1,3);
select substr(name, 3,5) from student;

select 
	left('abcdefg', 3),
	right('abcdefg', 3);

select	
	right('abcdefg', 4),
	left(right('abcdefg', 4),2),
	substr(right(('abcdefg', 4),1,2);


--특정 대상의 시작위치
select	
	'2026-02-14 10:11:36',
	strpos('2026-02-14 10:11:36', '-'),
	position(':' in '2026-02-14 10:11:36'),
	strpos('2026-02-14 10:11:36', '-'),
	substr('2026-02-14 10:11:36', 5+1),
	substr('2026-02-14 10:11:36', (strpos('2026-02-14 10:11:36', '-'))+1),
	strpos(substr('2026-02-14 10:11:36', (strpos('2026-02-14 10:11:36', '-'))+1),'-');


--split_part(대상값, 구분자, 몇번째)
select
	'2026-02-14',
	split_part('2026-02-14', '-', 1),
	split_part('2026-02-14', '-', 2),
	split_part('2026-02-14', '-', 3);

select 
	tel,
	split_part(tel, ')', 1),
	strpos(tel, ')'),
	substr(tel, 1,3),
	substr(tel, 1, strpos(tel')')-1)
from student;
--055)381-2158
--지역번호 추출


--lpad rpad 왼쪽 오른쪽 채우기
select
	lpad('문자', 10, '-'),
	rpad('abcd', '8', '*'),
	lpad(5::text,2,'0'),	--숫자::text 문자형태로 변환
	lpad(5::text,3,'0'),
	lpad(19::text,2,'0');


--공백/특정문자 양쪽제거
trim()
select 
	'*' || trim('abcd') || '*',
	'*' || ltrim('abcd') || '*',
	'*' || rtrim('abcd') || '*',
	'*' || 'abcd' || '*',
	ltrim('**abcd**', '*'),
	rtrim('//abcd//', '/');


--replace(대상, 찾는값, 바꿀값)
select
	replace('abcd', 'c', '!');

select
	birthday,
	replace(birthday::text, '-', '/')
from student;


--숫자
select
	round(1.123),
	round(1.789),
	round(1.789, 1), 	--소수점 1번째 자리수까지 반올림
	round(1.7891234, 3),
	round(1.7891234, 0),
	round(3421.7891234, -2),
	trunc(1.7891234, 2), --버림
	mod(15,4), --나머지 연산자
	15%4,
	ceil(123.123), --가장 인전합 큰 정수
	floor(123.123, --인전합 작은 점수
 	power(2,5), --제곱함수(2의5제곱)
	power(3,4);  --(3의4제곱)

	
--주의사항 나누기
select	
	7/2,  --정수/정수 → 결과도 정수(소수점 자리수 손실)
	7/2.0, --실수형 제시
	7::numeric/2; --numeric 자료형 변환


select	
	row_number() over() 행번호,
	ceil(row_number() over() / 3.0) 그룹번호,
	ceil(row_number() over() / 4.0) 팀번호,
	empno,
	ename
from emp;


--날짜
select	
	current_date, --현재날짜
	now() --현재날짜+시간
	current_timestamp;

select --날짜의 간격/기간
	age('2026-05-15', '2026-12-05'),
	age('2026-12-05', '2026-05-15'),
	'2026-12-05'::date, '2026-05-15'::Date;   --date날짜로 타입 변환 	날짜-날짜연산
	--일수단위의 차이
	

--월단위
select
	extract(month from age('2026-12-05', '2026-05-15')),
	extract(month from age('2026-12-05', '2024-05-15')),
	extract(year from age('2026-12-05', '2024-05-15')),
	extract(day from age('2026-12-05', '2024-05-15'))
	extract(year from age('2026-12-05', '2024-05-15')) * 12 + extract(month from age('2026-12-05', '2024-05-15'))
	age(current_date, '2024-05-15')
;


--날짜연산
select
	current_date + interval '3 months',
	current_date + interval '6 months',
	current_date + interval '9 months',
	current_date - interval '4 months',
	current_date - interval '3 years',
	(current_date - interval '3 days')::date  	--시간제외하고 날짜만 남기기
;


select
	now(),
	current_timestamp,
	date_trunc('day', now()),
	date_trunc('month', now()),
	date_trunc('year', now()),
	current_date +7, --date 타입 + 연산 일단위 계산
	current_date +interval '7 days',
	date_trunc('month', current_date + interval '1 month'), --다음달의 첫날
	((date_trunc('month', current_date)) - interval '1 day')::date, --저번달의 마지막날
	(date_trunc('month', current_date))::date - 1
;


--current_date
--current_timestamp

select
	hiredate,
	extract(year from hiredate),
	extract(month from hiredate),
	extract(day from hiredate),
	age(current_date, hiredate) --오늘기준 근속일
from emp;
