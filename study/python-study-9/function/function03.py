# 재귀함수
# 함수안에서 자기 자신(함수)을 다시 호출하는 구조

# 끝나는 조건(retrun 필수)

# 무한루프(호출)
# def hello():
#     print("Hello")
#     hello()
# hello()

def hello(count):
    if count == 0:
        return
    print("hello", count)
    count -= 1
    hello(count)

hello(5)

def countdown(n):
    if n == 0:
        print("발사")
        return
    print(n)
    countdown(n-1)

countdown(3)

# 팩토리얼

# 반복문
# 재귀함수

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n-1)

print(factorial(5))

# 반복
def factorial2(n):
    result = 1
    for i in range(1, n+1):
        result = result * i

        return result

print(factorial2(5))

# 리스트의 합계 처리 / 재귀함수
def sum_list(nums):
    if not nums:
        return 0
    return num[0] + sum_list(nums[1:,])
# print(sum_list([1,2,3,4,5]))

# 피보나치 수열
def fib(n):
    if n < 2:
        retrun n
    return fib(n-1) + fib(n-2)

print([fib(i) for i in range(10)])

# 회문 판단
def is_palindrome(word):
    if len(word) < 2:
        retrun True
    if word[0] != word[-1]:
        return False
    retrun is_palindrome(word[1:-1])

print(is_palindrome('level'))
print(is_palindrome('hello'))