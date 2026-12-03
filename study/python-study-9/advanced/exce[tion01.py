# 예외(Exception)
'''
10/0 ZeroDivisionError
int('123')
int('abc') ValueError
[1,2,3][5] IndexError
{'a':100, 'b':300}['c'] KeyError
'''

# 예외처리 : 에러 발생시, 프로그램 종료가 아니라 예외를 대처하고 계속 진행
# try ~ except : try 영역 코드 실행중 에러가 발생하면 except 블록 실행

try:
    print("코드 실행부분")
except:
    print("예외 발생시 실행 부분")

# print(10 / 0)    
print("끝")

try:
    print("before")
    print(10 / 0)
    print("after")
except:
    print("0으로 나누면 안됩니다")

print("끝2")

# 예외별로 구분해서 처리하기
x = [1,2,3]
try:
    index, y = map(int, input("index y :").split())
    print(x[index] / y)
except ZeroDivisionError:
    print("0으로 못나눔 y 0말고 다른숫자")
except ValueError:
    print("숫자형으로 입력요청")
except IndexError:
    print("인덱스 0~2까지만 가능")
except:
    print("에외발생")

# 예외 메시지 정보 확인
try:
    print(10 / 0)
except Exception as e:
    print(type(e))
    print(type(e).__name__)
    print(e)

# try except    else finally
# else : try 실행시 예외가 발생하지 않으면 실행
# finally : 항상 실행

try:
    x = int(input("나누는 숫자"))
    result = 10 / x
except Exception as e:
    print("예외발생", e)
else:
    print("나눈결과:", result)
finally:
    print("끝")

# 예외 발생시키기
# raise
def check_age(age):
    if age < 0:
        raise ValueError("나이는 0이상으로 입력")
    return age

try:
    check_age(-5)
except Exception as e:
    print("예외발생", e)

# 커스텀으로 예외를 생성 : Exception 상속
class VeryHungryError(Exception):
    def __init__(self):
        super().__init__("너무 배고파서 어지뤄움")

def time_check(hour):
    if hour >= 16:
        raise VeryHungryError
        return hour

time_check(12)
try:
    time_check(20)
except VeryHungryError:
    print("시간이 늦었으니 간식 제공")

while True:
    try:
        age = int(input("나이를 입력 : "))
        break
    except:
        print("나이를 숫자로 제대로 입력")
print("입력한 나이 : ", age)

# if True:
#     abc = "abc"
# else:
#     dd = "dd"
# abc
# dd