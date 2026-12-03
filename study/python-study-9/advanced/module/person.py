# 클래스 정의 모듈

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greeting(self):
        print(f"안녕하세요 {self.name}입니다. {self.age}살 입니다")