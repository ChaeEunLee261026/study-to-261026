# #퀴즈
# [파이썬 퀴즈13 - 함수]

# 문제1)
# 정수를 받아서 짝수면 True, 홀수면 False 를 반환하는 함수 is_even 을 만드세요.
# (짝수인지 홀수인지 판단하는 기준은 % 연산자)

print("1번 문제")
def is_even(number):
    if number % 2 == 0:
        return True #짝수 true
    else:
        return False #홀수 false

print(is_even(2))
print(is_even(5))
print('-'*50)

# 문제2)
# 리스트를 받아서 (최솟값, 최댓값, 평균) 을 반환하는 함수 get_stats 를 만드세요.
# min, max, sum 함수를 사용하지 않고 반복문으로 구현하세요.

print("2번 문제")
def get_stats(numbers):
    minimum = numbers[0]
    maximum = numbers[0]
    total = 0

    for number in numbers:
        if number < minimum:
            minimum = number

        if number > maximum:
            maximum = number

        total += number

    average = total / len(numbers)

    return minimum, maximum, average

numbers = [10, 20, 30, 40, 50]
print(get_stats(numbers))
print('-'*50)

# 문제3)
# 시간(0~23)을 받아서 식사 구분을 반환하는 함수 get_meal 을 만드세요.
# 6~10시 아침 / 11~14시 점심 / 17~20시 저녁 / 21~23시 야식 / 그 외 금식

print("3번 문제")
def get_meal(hour):
    if 6 <= hour <= 10:
        return "아침"
    elif 11 <= hour <= 14:
        return "점심"
    elif 17 <= hour <= 20:
        return "저녁"
    elif 21 <= hour <= 23:
        return "야식"
    else:
        return "금식"

print(get_meal(8))
print(get_meal(12))
print(get_meal(19))
print(get_meal(22))
print(get_meal(15))
print('-'*50)

# 문제4)
# 점수를 여러 개 받아서(가변 인수) 평균을 반환하는 함수 average 를 만드세요.
# 키워드 인수 digits 로 소수점 자리수를 지정할 수 있게 하고, 기본값은 1 입니다.
# average(90, 85, 77) → 84.0
# average(90, 85, 77, digits=2) → 84.0

print("4번 문제")
def average(*args, digits=1):
    total = 0

    for score in args:
        total += score

    result = total / len(args)

    return round(result, digits)

print(average(90, 85, 77))
print(average(90, 85, 77, digits=2))