#퀴즈
# [파이썬 퀴즈10 - 문자열 처리]

# 문제1)
# 파일 경로 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe' 에서
# 파일 이름 'python.exe' 만 출력하세요. (split 사용)

print("1번 문제")
site = 'C:\\Users\\dojang\\AppData\\Local\\Programs\\Python\\Python36\\python.exe'
result = site.split("\\")[-1]
print(result)
print('-'*50)

# 문제2)
# 문장을 입력 받아서
# - 공백을 제외한 글자 수
# - 단어 수
# - 'the' 가 몇 번 나오는지 (대소문자 구분 없이, 단어 단위)
# 를 출력하세요.

# 2번 테스트 문장
# There is the other theme in THE theater
# -공백제외글자수:32
# -단어수:8
# -the:2

print("2번 문제")
text = 'There is the other theme in THE theater'
print("공백을 제외한 글자 수: ", len(text.replace(' ', ''))) #앞 '' 띄어쓰기 안하면 39로 인식
print("단어수: ", len(text.split()))
print("the의 등장 횟수: ", text.lower().split().count('the'))
print('-'*50)

# 문제3)
# 전화번호를 '010-1234-5678' 형식으로 입력 받아서
# 가운데 4자리를 **** 로 바꿔 출력하세요. → 010-****-5678

print("3번 문제")
number = '010-1234-5678'
#         0123 4 5678 9 101112  
result = number[0:4] + '****' + number[8:13]
print(result)
print('-'*50)

# 문제4)
# 상품명과 가격을 '상품명:가격' 형식으로 콤마로 구분해 입력 받아서
# 아래처럼 영수증 형태로 출력하세요.
# 입력 예) 사과:3000,우유:2500,빵:4200
# 출력 예)
# 사과          3,000원
# 우유          2,500원
# 빵            4,200원
# ------------------------
# 합계          9,700원

print("4번 문제")
p_list = '사과:3000,우유:2500,빵:4200'

products = p_list.split(',')
total_price = 0

for item in products:
    result = item.split(':')

    product = result[0]
    price = int(result[1])

    print(f'{product:<12}{price:>10,}원')

    total_price += price

print("------------------------")
print(f'{"합계":<12}{total_price:>10,}원')

