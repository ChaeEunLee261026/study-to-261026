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

drop table t_member;

create table t_member
(
	id numeric(3) primary key,
	name varchar(16),
	--외래키 fk설정
	-- club_id numeric(3) references t_club(id) 기본설정
	-- lub_id numeric(3) references t_club(id) on delete cascade
	lub_id numeric(3) references t_club(id) on delete set null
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


--부모클래스 데이터 삭제 시도
select *
--delete
from t_club
where id = 3; --자식테이블에서 참조중이기 때문에 삭제 불가

--자식 테이블 데이터를 먼저 삭제 → 부모테이블 데이터 삭제

select *
--delete
from t_member
where club_id = 4;


--테이블 생성후, 추후에 외래키 추가 / 삭제
alter table t_member drop constraint t_member_club_id_fkey; --테이블_컬럼_fkey 

alter table t_member
add constraint fk_member_club foreign key(club_id) references t_club(id) on delete set null;

select * 
from information_schema.table_constraints
where table_name = 't_member';




