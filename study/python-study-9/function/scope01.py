# scope : 지역변수, 전역변수
# 전역변수 : 범위없이 선언한 변수
x = 10
def foo():
    print("foo() x:" , x)

foo()
print("전역 x:" , x)

# 함수 지역 내의 변수
def bar():
    y = 20
    print("bar() y:" , y)
bar()

# 함수 내부에 지역변수 이름이 전역변수와 같은 경우
x = 10
def change():
    x = 20 
    print("change() x:", x)

change()
print("전역 x:", x)

# global 키워드 사용
count = 0
def increase():
    global count
    count += 1

increase()
increase()
print("전역 count:", count)

# 함수_매개변수 리턴
def increase2(count):
    return count+1

count = 0
count = increase2(count)
count = increase2(count)
print("전역 count:", count)

# 리스트, 딕셔너리 global 없이 접근 가능
cart = []

def add_item(item): #매개변수도 함수내의 지역변수
    cart.append(item)

add_item('사과')
add_item('우유')
print('전역 cart:', cart)

# 함수 내부의 중첩 함수
def print_hello():
    hello = "hello"

    def print_message(): #함수 선언만으론 출력 x
        print("message()")
        print(hello)
    print_message()

print_hello()