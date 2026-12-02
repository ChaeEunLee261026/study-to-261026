#퀴즈
# [파이썬 퀴즈14 - 함수 응용]

# 문제1)
# 재귀 함수로 1부터 n 까지의 합을 구하는 함수 sum_to 를 만드세요.
# (재귀 함수는 함수 안에서 자기 자신을 다시 호출하는 함수)

print("1번 문제")
def sum_to(n):
    if n == 1:
        return 1
    return n + sum_to(n-1)
print(sum_to(5))
print('-'*50)

'''
참고수식_선생님 답안
totla = 0
n = 5
for i in range(1, n+1):
    total += i

def sum_to(n):
    if n == 1:
        retrun 1
    return n + sum_to(n-1)
print(sum_to(5))

for i in range(1,5):
    print(sum_to(i))
'''

# 문제2)
# 재귀 함수로 거듭제곱 power(base, exp) 를 만드세요. (** 연산자 사용하지 않기)
# power(2, 10) → 1024

print("2번 문제")
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
print(power(2, 10))
print('-'*50)

'''
참고수식_선생님 답안
# print(2 ** 10)
def power(base, exp): #2를 10번 곱해라
    if exp ==0:
        return base
    retrun base * power(base, exp -1)
print(power(2,10))
'''

# 문제3)
# files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']
# - filter 와 lambda 로 이미지 파일(.jpg, .png, .gif)만 출력하세요.
# - map 과 lambda 로 확장자만 뽑은 리스트를 출력하세요. (확장자가 없으면 '없음')

print("3번 문제")
files = ['font', '1.png', '10.jpg', '11.gif',
         '2.jpg', '3.png', 'table.xslx', 'spec.docx']

# 이미지 파일만 출력
image_files = filter(
    lambda x: x.endswith(('.jpg', '.png', '.gif')),
    files
)
print(list(image_files))

# 확장자만 추출
extensions = map(
    lambda x: x.split('.')[-1] if '.' in x else '없음',
    files
)
print(list(extensions))
print('-'*50)

'''
참고수식_선생님 답안
files = ['font', '1.png', '10.jpg', '11.gif', '2.jpg', '3.png', 'table.xslx', 'spec.docx']

image_files = list(filter(lambda f: f.split(".")[-1] in ['jpg', 'png' 'gif]), files))
print(image)files

ext_files = list(map(lambda f: f.split(".")[-1] if '.' in f else '없음', files))
print(ext_files)
'''

# 문제4)
# products = [
#     {'name': '노트북', 'price': 1200000, 'stock': 3},
#     {'name': '마우스', 'price': 25000, 'stock': 0},
#     {'name': '키보드', 'price': 89000, 'stock': 12},
#     {'name': '모니터', 'price': 300000, 'stock': 5},
# ]
# - 재고가 있는 상품만 가격이 비싼 순서로 이름을 출력하세요.
# - 전체 재고 금액(가격 x 재고)의 합을 출력하세요.

print("4번 문제")
products = [
    {'name': '노트북', 'price': 1200000, 'stock': 3},
    {'name': '마우스', 'price': 25000, 'stock': 0},
    {'name': '키보드', 'price': 89000, 'stock': 12},
    {'name': '모니터', 'price': 300000, 'stock': 5},
]

y_products = filter(
    lambda x: x ['stock'] > 0, products) #재고 상품확인

sorted_products = sorted(
    y_products, key=lambda x: x['price'], reverse = True) #가격 비싼

names = map(lambda x: x['name'],sorted_products)
print("재고 있음: ")
print(list(names))

total  = sum (map(lambda x: x['price'] * x['stock'], products))
print(f"전체 재고 및 금액: {total:,}") #f-string : 천 단위 콤마(,) 표시

'''
참고수식_선생님 답안
products = [
    {'name': '노트북', 'price': 1200000, 'stock': 3},
    {'name': '마우스', 'price': 25000, 'stock': 0},
    {'name': '키보드', 'price': 89000, 'stock': 12},
    {'name': '모니터', 'price': 300000, 'stock': 5},
]

products_stock = list(filter(lambda p : p['stock'] > 0, products))
print(products_stock)
products_sort = sorted(products_stock, key = lambda p : p['price'])
print(products_sort)
print([p['name']for p in products_sort])

for p in products_sort:
    print(p['name'])

total = 0
for p in products:
    total = total + (p['price'] * p['stock'])
print(total)
print(f'{total:,}원')

OR

total2 = sum(map(lambda p : p['price'] * p['stock'], products))
print(f'{total2:,}원')
'''