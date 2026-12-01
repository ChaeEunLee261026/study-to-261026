# 함수란?
# 함수정의 def 함수명():

def hello(): #함수정의  / 실행은 아직
    print("Hello world!")

# 함수호출
hello()
hello()

# bye() 함수의 정의 이전에서 호출 할 수 없음
def bye():
    print("byebye~")
bye()

def empty():
    pass #빈함수 / pass라고 코드를 남겨놔야 오류 안남

def add(a,b): #매개변수(parmeter) 있는 함수
    print(a,b)

add(10,20) #인수(argument)
add(1.5, 2.5)
add("안녕", "하세요")
# add(50, "원") → str(50) + "원"해야 나옴

# docstring 함수설명(함수첫줄 문자열)
def multiply(a,b):
# a,b 두 수를 곱해서 출력하는 함수
    print(a * b)

multiply(3,5)
print(multiply.__doc__)  #함수설명
help(multiply) #함수설명 요청

# return 존재하는 함수
def add2(a,b):
    return a+b

r1 = add2(10,20)
print(r1)
print(add2(10,20) + 50)

r2 = add(5,6)
print(r2) #None값 출력_return이 없는 경우

# 함수 내부에서 return은 바로 반환하고 함수를 종료
def check(n):
    if n < 0:
        return '음수'
    
    print(n)
    return '0또는 양수'
    print(n, 'return 뒤')

print(check(-5), check(10))

# 값 여러개 반환
def add_sub(a,b):
    return a+b, a-b

print(add_sub(5,3))
add, sub = add_sub(5,3)
print(add, sub)

# 함수호출
# 해당 함수 실행으로 이동 → 함수 실행이 모두 끝나면, 함수를 호출했던 위치로 돌아와서 다시 이어서 실행
def mul(a,b):
    c = a*b
    return c

def add_mul(a,b):
    c = a + b
    d = mul(a, b)
    return c, d

print(add_mul(4,6))

# BMI 지수 계산 함수
def bmi(weight, height_cm):
    h =  height_cm / 100
    return round(weight / (h*h), 1)

print(bmi (75,175))