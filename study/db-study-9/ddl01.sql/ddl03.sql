DDL 제약조건 KEY
PK (Primary key) 기본키_테이블당 한개만 설정 가능
FK (Foreign key) 외래키_다른 테이블 식별 참조

create table t4
(
	no numeric(3) Primary key, --기본키 설정(not null, unique포함)
	name varchar(8),
	birth date
);

select * from t4;

insert into t4 values(1, 'name1', current_date);
insert into t4 values(1, 'name2', current_date); --pk 중복불가
insert into t4 values(null, 'name2', current_date); --pk null불가

--기본키 한개만 설정
create table t5
(
	no numeric(3) Primary key, --기본키 설정(not null, unique포함)
	id varchar(32) Primary key, --pk 두개 설정하는 표기 xxx
	name varchar(8),
	birth date
);

create table t5
(
	no numeric(3),
	id varchar(32),
	name varchar(8),
	birth date,
	constraint t4_pk Primary key(no, id) --no id 두개 칼럼을 묶어서 pk로 설정
);


insert into t5
values(1, '1', 'name1', current_date);

insert into t5
values(1, '2', 'name1', current_date);

select * from t5;

insert into t5
values(2, '1', 'name1', current_date);

insert into t5
values(2, '2', 'name1', current_date);

--------

FK (외래키)
student (profno 컬럼) → professor(profno)

FK (외래키) : 다른 테이블에 있는 키값 참조하는 컬럼
-참조하는 테이블(부모테이블)에 존재하는 값만 사용 가능 +null도 가능
-외래키 대상으로 설정된 부모테이블 입장 : 자신을 참조하는 자식테이블 데이터가 존재하면, 설정에 따라 삭제 불가(+삭제가능)

외래키 삭제 조건
on delete cascade → 해당값 참조하는 자식 데이터도 같이 삭제
on delete set null → 부모값 삭제시 자식 데이터를 null로 변경
on delete set default → 부모값 삭제시 자식 데이터를 default로 변경
on delete no action → 참조하는 자식값이 있으면 부모 데이터 삭제 불가(기본값)

--맴버, 취미클럽
create table t_club
(
	id numeric(3) primary key,
	name varchar(16)
);

create table t_member
(
	id numeric(3) primary key,
	name varchar(16),
	--외래키 fk설정
	club_id numeric(3) references t_club(id)
);

select * from t_club;
select * from t_member;

insert into t_club values(1, '독서');
insert into t_club values(2, '낮잠');
insert into t_club values(3, '등산');
insert into t_club values(4, '낚시');

insert into t_member values(1, 'name1', 2), 
						   (2, 'name2', 1),
						   (3, 'name3', 4);
						   
select * from t_member m, t_club c
where m.club_id = c.id;

insert into t_member values (3, 'name4', 4); --pk중복 id 3
insert into t_member values (null, 'name4', 4); --pk not null 
insert into t_member values (4, 'name4', 5); --참조하는 부모테이블에 없는 값 / 1~4만 존재, 5는 없음

insert into t_member values (4, 'name4', null);
insert into t_member values (5, 'name5', 3);

select * 
from t_member m left outer join t_club c
on b.club_id = c.id;