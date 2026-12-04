# quiz01_2문제 / lotto.py

import random #랜덤번호 생성
def make_numbers(count=6):
    numbers = random.sample(range(1,46), count)
    numbers.sort()
    return numbers

def check(my, win):
    return len(set(my).intersection(win))