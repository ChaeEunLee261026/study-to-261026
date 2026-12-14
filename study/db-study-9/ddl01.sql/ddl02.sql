DDL 테이블 제약조건
- DEFAULT : 저장되는 값이 없을때 저장할 기본값

create table new_table3 --테이블 설계 정의 	테이블 스키마
(
	no numeric(3) default 0, --3자리 숫자
	name varchar(8) default 'noname', --8자리 문자
	birth date default current_date --날짜
);

insert into new_table3
values(1, 'name1', '2020-02-01');

select * from new_table3;

insert into new_table3
values(2, null, '2020-02-02'); --null이라는 값을 지정해서 저장

insert into new_table3 (no, birth)
values(3,'2020-02-01'); --지정하지않은 name 컬럼은 기본값(default) 적용

insert into new_table3 (no, name)
values(4,'name4');

insert into new_table3 (name, birth)
values('name5','2020-02-05');

insert into new_table3
values(default, default, default);

insert into new_table3 
values(6,'name6', default);

------
UNIQUE : 중복되지 않는 유일한 값
not null : null값은 저장불가(꼭 값이 있어야함)

무결성(DB기본 내용 → 키값 → 중복x + not null)

	 ✔정확성 : 실제값이 정확하게 올바르게 저장
		키 저장 : 172.4 → 1724
		   생일 : 1995-10-30 → 1995-20-30
		   
     ✔일관성 : 같은 의미를 가진 데이터는 일관된 값을 보존(보유) - 데이터가 동일
	 		 식당 테이블 키오스크 : 15,000원
			 식당 포스기(인포카운터) : 13,000원

	 ✔완전성 : 필요 데이터가 존재
			 회원가입 → 전화번호 인증 필수 → 전화번호:null ?? xxx
			 배달주문 → 메뉴O, 주문자O → 메뉴만 있고 주문자가 없다 ?? xxx
			 
	 ✔신뢰성 : 데이터에 대한 믿음(신뢰)
	 		 계좌잔액 10만원 → 조회할때마다 10만원 → 8만원 9만원 금액상이 ?? xx
			 신발구매 → 재고확인 1개 → 창고 → 가지러갔더니 재고 0? ?? xx
	 
------
CHECK : 저장 가능한 범위 설정
create table t1
(
	no numeric(3) unique,
	name varchar(8) not null,
	birth date
);

insert into t1
values(1, 'name1', current_date);

insert into t1
values(2, null, current_date); --not null 제약인 name 컬럼에 null 저장시도 → xxx

insert into t1
values(2, 'name2', current_date);

select * from t1;

insert into t1
values(2, 'name3', current_date); --unique 제약인 no 컬럼값에 중복된 값 저장 시도 → xxx

insert into t1
values(3, 'name3', current_date); --중복 아니면 잘 저장됨

insert into t1 (no, birth) -- name 컬럼 생략
values(4, current_date);   -- dafault가 있으면 default 저장, 생략한 name에는 null이 저장될 예정
						   -- not null 제약 위배

						   
insert into t1 (name, birth) -- no컬럼 생략 no unique보유
values('name4', current_date); -- null저장 가능, 중복된 값 저장 불가

------
create table t2
(
	no numeric(3) constraint t2_no_unique unique, --constraint 제약이름
	name varchar(8) constraint t2_name_notnull not null,
	birth date,
	score numeric(3) constraint t2_score_check check (score between 0 and 100),
	pass varchar(2) constraint t2_pass_check check (pass in ('y', 'n')) -- Y|N 	T|F   True|False   1|0
	-- pass boolean 
);

데이터타입
숫자 / 문자 / 날짜
numeric, interger --숫자
varchar, text     --문자
deta, timestamp   --날짜


numeric(자릿수)
numeric(3) : 3자리수
numeric(6) : 6자리수

numeric(전체자리수, 소수점자리수)
numeric(6,3) : 전체 6자리, 소수점 3자리
			   123.456 O
			   10.551  O
			   1234.56 x
numeric : 자리수 없이 표기 → 제한없이 숫자

varchar(글자수)
varchar(6) : 6글자, 한글 6글자 포함
		   바이트 : 숫자영문 1바이트, 한글 3바이트
		   varchar(12) → 12자리? 12byte? 인식기준 확인
		   만약 12byte로 인식시 한글(한글자 3byte) 저장하면 4글자까지 제한(byte인식 oracle db)

date / timestamp
boolean True/False

------
insert into t2
values(1, 'name1', current_date, 60, 'y');

select * from t2;

insert into t2
values(1, 'name1', current_date, 60, 'y'); --no unique 위배

insert into t2
values(2, null, current_date, 60, 'y'); --name not null 위배

insert into t2
values(2, 'name2', current_date, 160, 'y'); --score (0~100) 위배

insert into t2
values(2, 'name2', current_date, 70, 't'); --pass('y', 'n') 위배

insert into t2
values(2, 'name2', current_date, 70, 'y');

insert into t2
values(3, 'name3', current_date, 66, 'n');

------
boolean컬럼

create table t3
(
	no integer,
	pass boolean default false
);

insert into t3 values(1, true);
insert into t3 values(2, false);
insert into t3 values(3);

select * from t3;
select * from t3 where pass = false;
select * from t3 where pass;
select * from t3 where not pass;

select *
from information_schema.table_constraints
where table_name = 't2';


