# lambda : 함수를 간단하게 선언 / 하나의 식으로 간단하게 표현, 변수선언 X
# 다른 함수의 세부 기능을 정의해서 전달할때 주로 사용

def plus_ten(x):
    return x + 10
print(plus_ten(50))

plus_ten2 = lambda x: x + 10
print(plus_ten2(90))

print((lambda x: x+10)(5))

add = lambda a, b : a + b
print(add(4,5))

nums = [1,2,3,4,5]
print(list(map(lambda x: x + 10, nums)))
print(list(map(lambda a: a * a, nums)))

strs = ['abc', 'def', 'ggg', 'hhh']
print(list(map(len,strs)))

# 조건부 표현식 / lambda함수 수행 결과를 반환(if에 else를 함께 사용)
print(list(map(lambda x: str(x) if x < 3 else x, nums)))

# 리스트 2개 사용
a = [1,2,3]
b = [10,20,30]

print(list(map(lambda x, y : x + y, a, b)))

# filter
nums = [1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda n : n > 5, nums)))
print(list(filter(lambda n : n % 2 != 0, nums)))

# 리스트 표현식(컴프리핸션)
print([x for x in nums if x % 2 == 0])

# sorted 정렬시 정렬 기준 key =
words = ['banana', 'kiwi', 'apple', 'cherry']
print(sorted(words))
print(sorted(words, reverse=True))
# 제일 마지막 글자 기준 정렬시
print(sorted(words, key=lambda x : x[-1]))
# 글자수 길이 기준 정렬
print(sorted(words, key=lambda x : len(x)))
print(sorted(words, key=lambda x : len(x), reverse=True))

print(max(words))
print(min(words))
print(min(words, key=len))
print(min(words, key=lambda w : len(w)))

students = [('김사장', 90),('최사장', 95), ('이사장', 85)]
print(sorted(students)) #사전기준 이름 정렬
print(sorted(students, key=lambda s : s[1])) #점수 낮은 순으로 출력
print(sorted(students, key=lambda s : s[1], reverse=True)) #점수 높은 순으로 출력

products = [
    {'name':'노트북', 'price':1200000},
    {'name':'키보드', 'price':350000},
    {'name':'마우스', 'price':89000}
    ]
print(sorted(products, key=lambda p : p['price'])) #가격기준 정렬
print(min(products, key=lambda p : p['price']))

product = min(products, key=lambda p : p['price'])
print(product)
print(product['name'])
print(product['price'])