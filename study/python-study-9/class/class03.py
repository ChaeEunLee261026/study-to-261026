# 클래스 상속
# 상속 : 물려받기 기존(부모)클래스 기능을 물려받아서 새 클래스 만들기

# clasee 새클래스(부모클래스):

class Person:
    def greeting(self):
        print("안녕하세요~ Person")

class Student(Person):
    def study(self):
        print("공부하기~ Strudent")

s1 = Student()
s1.study()
s1.greeting()

print(isinstance(s1,Student))
print(isinstance(s1,Person))
print(issubclass(Student, Person)) #자식 클래스인지 체크

# 상속관계(is-a) vs 포함관계(has-a)
# ex) Student는 Person이다 → 상속관계
# Cat은 Person이다 → 상속관계 X

# 학생은 가방을 가지고 있다 → 포함관계
# 학생은 볼펜을 가지고 있다
# 학생은 사람을 가지고 있다 → 포함관계 X
# 포함관계는 내부에 속성(변수)으로 선언해서 사용

# 사람목록 관리
class PersonList: #사람 관리하려는 클래스는 사람목록을 has a 충족
    def __init__(self):
        self.person_list = []

    def append_person(self, person):
        self.person_list.append(person)

class Person:
    def __init__(self,name):
        print('Person __init__')
        self.name = name

plist = PersonList()
p1 = Person("p1")
plist.append_person(p1)
plist.append_person(Person("p2"))

print(plist.person_list)
print([p.name for p in plist.person_list])
print([vars(p) for p in plist.person_list])

class Student(Person):
    def __init__(self, name, school): 
        super(). __init__(name) #부모(기반)클래스의 생성자 호출
        # self.name = name
        self.school = school

s1 = Student('내이름', '한국대')
print(s1.name, s1.school)
print(vars(s1))

plist.append_person(s1)
print([vars(p) for p in plist.person_list])

# 메소드 오버라이딩 : 부모클래스의 메소드를 재정의_업그레이드 (덮어쓰기 기능)

class Person2:
    def __init__(self,name):
        print('Person __init__')
        self.name = name

    def greeting(self):
        print("안녕하세요~ 저는 ", self.name , "입니다" )

class Student2(Person2): #생성자 선언이 없으면 부모클래스 생성자는 자동으로 불러줌
    def greeting(self):
        super().greeting() #부모클래스의 메소드 호출
        print('저는 학생입니다.')

class Teacher2(Person2):
    def greeting(self):
        print(f'안녕하세요 {self.name} 선생님입니다. ')

p5 = Person2('사람이름')
s5 = Student2("학생이름")
t5 = Teacher2("선생이름")
p5.greeting()
s5.greeting()
t5.greeting()

# 상속 + 재정의 활용 예시
class Shape: #도형
    def __init__(self, name):
        self.name = name

    def area(self):
        return 0
    
    def show(self):
        print(f'{self.name} 넓이 : {self.area()}')

class Rectangle(Shape): #사각형
    def __init__(self, width, height):
        super().__init__("사각형")
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height

class Circle(Shape): #원
    def __init__(self, radius):
        super().__init__("원")
        self.radius = radius

    def area(self):
        return self.radius * self.radius * 3.14

r1 = Rectangle(10, 5)
c1 = Circle(6)

r1.show()
c1.show()

# 다형성 : 동일한 방법으로 수행했는데, 각각 상황/객체에 맞는 다른 수행 결과가 발생하는 것