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