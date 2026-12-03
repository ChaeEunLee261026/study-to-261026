# 모듈 가져오기(squre.py & person.py)
import square

print(square.base)
print(square.square(5))

# import person
from person import Person

p1 = Person("이름", 50)
print(vars(p1))
print(p1.name)
p1.greeting()

import hello #모듈로 import해서 활용
# 실행 main.py 실행
print(hello.add(20,30))

print(__name__) #현재 위치에서 출력한 name임


# import calcpkg
# print(calcpkg.operation.add(30,44))
# print(calcpkg.geometry.r_area(4,5))

# import calcpkg.operation
# print(calcpkg.operation.add(30,40))

from calcpkg.operation import add
print(add(34,55))

from calcpkg.geometry import t_area
print(t_area(4,5))