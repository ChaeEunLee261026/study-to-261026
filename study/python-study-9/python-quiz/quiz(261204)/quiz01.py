#퀴즈
# [파이썬 퀴즈16 - 예외 처리 / 모듈]

# 문제1)
# 두 숫자와 연산자(+, -, *, /)를 입력 받아서 계산 결과를 출력하는 계산기를 만드세요.
# - 숫자가 아닌 값을 입력하면 '숫자를 입력하세요'
# - 0으로 나누면 '0으로 나눌 수 없습니다'
# - 지원하지 않는 연산자면 직접 ValueError 를 발생시켜 '지원하지 않는 연산자' 출력
# 'q' 를 입력할 때까지 반복합니다.
# 입력 예) 10 / 3

print("1번 문제")
while True:
    answer = input("계산식 입력_공백유지(종료:q): ")

    if answer =="q":
        print("계산기 종료")
        break

    try:
        num1, operator, num2 = answer.split() #공백기준 나누기

        try:
            num1 = float(num1)
            num2 = float(num2)

        except ValueError:
            print("숫자입력: ")
            continue

        if operator == "+":
            result = num1 + num2
        
        elif operator == "-":
            result = num1 - num2

        elif operator == "*":
            result = num1 * num2

        elif operator == "/":
            if num2 == 0:
                raise ZeroDivisionError
            result = num1 / num2

        else:
            raise ValueError("지원하지 않는 연산자")
        print("계산결과: ", result)

    except ZeroDivisionError:
        print("0으로 나눌 수 없음")

    except ValueError:
        print("지원하지 않는 연산자")

    except Exception:
        print("올바른 계산식 입력")
print('-'*50)

# 문제2)
# quiz16 폴더에 lotto.py 모듈을 만들고
# - make_numbers(count=6) : 1~45 중 중복 없는 번호를 정렬해서 반환
# - check(my, win) : 맞은 개수 반환
# quiz16.py 에서 import 해서 5게임을 만들고 당첨 번호와 비교한 결과를 출력하세요.

import lotto
print("2번 문제")

win = lotto.make_numbers() #당첨번호 생성
print("당첨번호:", win)

for i in range(5): #5게임
    my = lotto.make_numbers()
    print(i + 1, "번째 게임:", my)

    count = lotto.check(my, win) #당첨번호 비교
    print("맞은개수:", count)

