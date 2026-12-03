print('hello.py 모듈입니다.')
print('hello.py __name', __name__ )

def add(a,b):
    return a+b

if __name__ == '__main__':
    print("hello.py 직접 실행")
    print(add(10,20))