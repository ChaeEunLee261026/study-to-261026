단일행 함수(일반함수)

null 값을 처리
조건에 따라서 처리

coalesce 대상이 null 일때 기본값
coalesce(대상, 기본값)
coalesce(대상1, 대상2, 대상3...) null이 아닌 첫번째 값


select
	sal,
	comm,
	(sal*12) + comm 연봉,  --null때문에 계산이 잘 안됨
	coalesce(comm, 12345),
	(sal*12) + coalesce(comm,0) 연봉
from emp;


select
	sal,
	comm,
	sal*12 + comm
from emp
where comm is not null
union all
select
	sal,
	comm,
	sal*12
from emp
where comm is null;


select
	coalesce(null, 10),
	coalesce(5,10),
	coalesce(null,10,20,30),
	coalesce(null,null,20,30)
;


--case문
case 대상
	when 비교값 then 결과1
	when 비교값 then 결과2
	when 비교값 then 결과2
	else 결과4 --생략가능 → null 표시
end 


case
	when 조건 then 결과
	when 조건 then 결과
	else
end


select
 case 10
 	when 1 then'1이다' 	-- 10 == 1
	when 5 then'5이다'	-- 10 == 5
	when 10 then'10이다' -- 10 == 10
	else '모르겠다'
end
;

select
	deptno,
	case deptno
		when 10 then '10번부서네'
		else '10번부서가 아니네'
	end
from emp;

-- 1,2 저학년 / 3,4 고학년
select
	grade,
	case grade
		when 1 then '저학년'
		when 2 then '저학년'
		when 3 then '고학년'
		when 4 then '고학년'
	end,
	case
		when grade in(1,2) then '저학년'
		when grade between 3 and 4 then '고학년'
		else '몇학년?'
	end "컬럼별칭",
	grade 학년,
	grade as "학년"
from student;


select
	sal,
	comm,
	case
		when comm is null then sal*12
		when comm is not null then sal*12+comm
	end 연봉,
	case comm
		when null then sal*12
		else(sal*12+comm)
	end 연봉 --안되는 케이스
from emp;


select
	sal,
	case
	 	--when sal > 4000 then '엄청 많이 받네'
		when sal > 2000 then 
							(case 
								when sal > 4000 then '엄청많이받네' 
								else '2천보다 많이 받네'
							end)
		else '2000보다 적게받네'
	end
from emp;
