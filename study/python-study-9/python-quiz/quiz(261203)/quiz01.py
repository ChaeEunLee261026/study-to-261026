# #퀴즈
# [파이썬 퀴즈15]

# 연습1) 책 정보 출력하기 [클래스 기본, __init__, 속성, 메서드]
# Book 클래스를 만드세요.
# - 속성 : title(제목), author(저자), price(가격)
# - 메서드 : info() → '제목 / 저자 / 가격원' 출력 (가격은 세 자리 콤마)
# 책 2권을 만들어 각각 info()를 호출하세요.

#           title(제목), author(저자), price(가격)
# b1 = Book('파이썬 입문', '김파이', 18000)
# b2 = Book('데이터 분석', '이판다', 25000)

# 출력 예)
# 파이썬 입문 / 김파이 / 18,000원
# 데이터 분석 / 이판다 / 25,000원

print("1번 문제")
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self. author = author
        self.price = price

    def info(self):
        print(f"{self.title} / {self.author} / {self.price:,}원")

b1 = Book('파이썬 입문', '김파이', 18000)
b2 = Book('데이터 분석', '이판다', 25000)

b1.info()
b2.info()
print('-'*50)


# 연습2) 사각형 계산기 [값을 return 하는 메서드]
# Rectangle 클래스를 만드세요.
# - 속성 : w(가로), h(세로)
# - 메서드 : area() → 넓이 반환
# perimeter() → 둘레 반환
# is_square() → 정사각형이면 True, 아니면 False 반환
# 메서드 안에서 print 하지 말고 return 한 값을 밖에서 출력하세요.

# r = Rectangle(4, 6)
# print(r.area(), r.perimeter(), r.is_square())
# print(Rectangle(5, 5).is_square())

# 출력 예)
# 24 20 False
# True

print("2번 문제")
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
        return self. width * self.height

    def perimeter(self):
        return(self.width + self.height) *2

    def is_square(self):
        return self.width == self.height

r = Rectangle(4,6)
print(r.area(), r.perimeter(), r.is_square())
print(Rectangle(5, 5).is_square())
print('-'*50)

# 연습3) 상자 비교하기 [다른 인스턴스를 매개변수로 받기]
# Box 클래스를 만드세요.
# - 속성 : name, weight(무게)
# - 메서드 : is_heavier(other) → 내 무게가 other보다 무거우면 True
# total_weight(other) → 두 상자의 무게 합 반환
# other 도 Box 인스턴스이므로 other.weight 로 무게를 꺼낼 수 있습니다.

# a = Box('A상자', 12)
# b = Box('B상자', 8)
# print(a.is_heavier(b), b.is_heavier(a), a.total_weight(b))

# 출력 예)
# True False 20

print("3번 문제")
class Box:
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight

    def is_heavier(self, other): #상자 무게 비교
        return self.weight > other.weight

    def total_weight(self, other):
        return self.weight + other.weight

a = Box('A상자', 12)
b = Box('B상자', 8)
print(a.is_heavier(b), b.is_heavier(a), a.total_weight(b))
print('-'*50)

# 연습4) 장바구니 등급 [딕셔너리 속성, 반복문, 조건 반환]
# Cart 클래스를 만드세요.
# - 속성 : owner(주인), items(빈 딕셔너리로 시작)
# - 메서드 : add(name, price) → items에 상품 추가
# total() → 상품 가격 합계 반환 (sum 사용하지 않고 반복문으로)
# level() → 합계 50000 이상 'VIP', 20000 이상 '일반', 나머지 '신규' 반환
# (level 안에서 self.total() 을 불러서 사용하세요)

# c = Cart('홍길동')
# c.add('키보드', 30000)
# c.add('마우스', 15000)
# c.add('패드', 8000)
# print(c.items)
# print(c.total(), c.level())

# c2 = Cart('마리아')
# c2.add('펜', 3000)
# print(c2.total(), c2.level())

# 출력 예)
# {'키보드': 30000, '마우스': 15000, '패드': 8000}
# 53000 VIP
# 3000 신규

print("4번 문제")
class Cart:
    def __init__(self, owner):
        self.owner = owner
        self.items = {}

    def add(self, name, price):
        self.items[name] = price

    def total(self):
        total_price = 0
        for price in self.items.values():
            total_price += price
        return total_price

    def level(self):
        price = self.total()

        if price >= 50000:
            return 'VIP'
        elif price >= 20000:
           return '일반' 
        else:
            return '신규'

c = Cart('홍길동')
c.add('키보드', 30000)
c.add('마우스', 15000)
c.add('패드', 8000)

print(c.items)
print(c.total(), c.level())

c2 = Cart('마리아')
c2.add('펜', 3000)

print(c2.total(), c2.level())
print('-'*50)

# 연습5) 탈것 상속 [상속, 오버라이딩, 리스트 반복]
# Vehicle 클래스 : 속성 name, 메서드 move() → '이동합니다' 반환
# - Car 는 Vehicle 을 상속받아 move() 를 '도로를 달립니다' 로 오버라이딩
# - Boat 는 Vehicle 을 상속받아 move() 를 '물 위를 갑니다' 로 오버라이딩
# - Bike 는 Vehicle 을 상속만 받고 아무것도 바꾸지 않음 (pass)
# 세 탈것을 리스트에 넣고 반복문으로 '이름: 이동 방법' 을 출력하세요.

# vehicles = [Car('승용차'), Boat('요트'), Bike('자전거')]

# 출력 예)
# 승용차: 도로를 달립니다
# 요트: 물 위를 갑니다
# 자전거: 이동합니다
# ※ 생각해 보기: Bike 는 move() 를 만들지 않았는데 왜 '이동합니다' 가 나올까요?

print("5번 문제")
class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        return'이동합니다'

class Car(Vehicle):
    def move(self):
        return '도로를 달립니다'

class Boat(Vehicle):
    def move(self):
        return '물 위를 갑니다'

class Bike(Vehicle):
    pass #아무것도 실행하지 않고 넘김

vehicles = [Car('승용차'), Boat('요트'), Bike('자전거')]

for v in vehicles:
    print(f'{v.name}: {v.move()}')