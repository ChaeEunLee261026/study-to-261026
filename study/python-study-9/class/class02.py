# 정적 속성, 정적 메소드
# 클래스속성, 클래스메소드

# 클래스 속성 : 모든 인스턴스가 공유 사용

class Person:
    count = 0 #클래스 속성
    def __init__(self, name):
        self.name = name #인스턴스 속성(각 생성된 객체들이 독립적으로 보유한)
        Person.count += 1 #클래스이름.속성

P1 = Person("제임스") #생성할때마다 클래스 속성 person.count += 1 증가
P2 = Person("마리아")
print(Person.count)
P3 = Person("아담")
print(Person.count)

class Bag:
    # 클래스 속성
    items = [] #기빙안에 담긴 품목들 리스트
    #  __init__ 생략 (생성자에서 딱히 할일 없으면 생략 가능)
    def put(self, item):
        self.items.append(item)

b1 = Bag()
b1.put("책")

b2 = Bag()
b2.put("안경")

print(b1.items)
print(b2.items)
print(Bag.items)

class Bag2:
    def __init__(self):
        self.items = [] #인스턴스 속성(만들어진 객체가 독립적으로 보유한 변수/속성)

    def put(self, item):
        self.items.append(item)

b3 = Bag2()
b3.put('텀블러')

b4 = Bag2()
b4.put('초코바')

print(b3.items)
print(b4.items)

# 정적 메소드
class Calc: #Calc 계산기 역할
    # 인스턴스 메소드
    def greeting(self):
        print("안녕 난 계산기야")

    @staticmethod #self 매개변수 없이 선언 / @~데코레이터 (포스트잇 느낌)
    def add(a, b):
        print(a + b)
    
    @staticmethod
    def mul(a, b):
        print(a * b)


Calc.add(10,20)
Calc.mul(4,6)

# Calc.greeting() 인스턴스 메소드는 클래스명으로 호출x
c1 = Calc()
c1.greeting() #c1객체에게 greeting()함수 호출

# 클래스 메소드 : 첫 매개변수 cls 클래스 자신
class Person2:
    count = 0

    def __init__(self, name): #생성자
        self.name = name #인스턴스 속성 name 변수
        Person2.count += 1

    def greeting(self):
        print("안녕 난 ", self.name, "입니다")

    @classmethod
    def print_count(cls) : #cls클래스는 여기서 cls는 person2 클래스를 의미
        print(f'Person2 {cls.count} 명 생성 되었습니다.')

    @classmethod
    def create(cls, name): #생성패턴(Factory패턴)
        return cls(name)

james = Person2("제임스")
Person2.print_count()
maria = Person2.create("마리아")

Person2.print_count()
print(maria.name) #인스턴스 속성

'''
<정리>
인스턴스 메소드     메소드(self)                    : 생성된 인스턴스객체가 수행하는 기능
클래스 메소드       메소드(cls)   @classmethod      : 클래스 자체 속성을 활용해서 수행하는 기능
정적 메소드         메소드()      @staticmethod     : 인스턴스와 클래스 속성 관계없이 그냥 일반 함수
'''

def valid_trade(amount):
        return 0 <= amount <= 100000000


# 한 계좌에서 거래당 처리 가능한 금액 최대 : 1억
class Account:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self): #인스턴스 메소드_각자 가진 잔액을 표시
        print("잔액은 : ", self.balance)

    @staticmethod
    def valid_one_trade(amount):
        return 0 <= amount <= 100000000

a1 = Account(5000)
a1.show_balance()

print(valid_trade(500000))
print(Account.valid_one_trade(500000)) #Acoount 관련 일회 금액 확인