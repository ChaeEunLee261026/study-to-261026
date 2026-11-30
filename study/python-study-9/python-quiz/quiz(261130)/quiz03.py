#퀴즈
# [파이썬 퀴즈12 - 회문 판별, N-gram]

# 문제1) 회문 판별
# 단어를 입력 받아서 회문(거꾸로 읽어도 같은 단어)인지 True / False 로 출력하세요.
# 예) level → True, hello → False
# - 방법1 : 반복문으로 앞뒤 글자 비교
# - 방법2 : 슬라이스로 뒤집어서 비교

# +옵션) 문장 회문 : 공백과 대소문자를 무시하고 판별
# 예) 'Was it a car or a cat I saw' → True

print("1번 문제")
# 방법1-반복문
print("방법1-반복문")
word = input("단어 입력: ")
result = True

for i in range(len(word) // 2):
    if word[i] != word[-i-1]:
        result = False
        break
print(result)

# 방법2-슬라이스
print("방법2-슬라이스")
text = input("문장 입력: ")

text = text.lower() #소문자 변환
text = text.replace(' ', '')
result = text == text[::-1] #text[::-1] 문자열을 거꾸로 뒤집음
print(result)
