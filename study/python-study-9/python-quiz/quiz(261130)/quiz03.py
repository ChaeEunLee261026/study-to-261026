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

'''
참고수식_선생님 답안
word1 = 'refer'
word2 = 'river'

print(word1)
print(word1[0:4])
print(word1[::-1]) #::-1 단어가 뒤로 뒤짐힘
print(word2[::-1])

print(word1 == word1[::-1])
print(word2 == word2[::-1])
'''

# 방법2-슬라이스
print("방법2-슬라이스")
text = input("문장 입력: ")

text = text.lower() #소문자 변환
text = text.replace(' ', '')
result = text == text[::-1] #text[::-1] 문자열을 거꾸로 뒤집음
print(result)
print('-'*50)

# 문제2) 2-gram
# 문자열 'Hello' 를 2글자씩 묶어 출력하세요.
# He
# el
# ll
# lo

print("2번 문제")
h_text = "Hello"
print(h_text[0:2])
print(h_text[2:4])
print(h_text[3:5])
print('-'*50)

'''
참고수식_선생님 답안
word = "Hello"
print(word[0], word[1], sep="")

OR

word = "Hello"
for i in range(len(word)-1):
    print(word[i], word[i+1], sep="")
'''

# 문제3) 단어 N-gram
# 문장과 숫자 n 을 입력 받아서 단어 단위 n-gram 을 출력하세요.
# 입력 예) this is python script / 3
# 출력 예)
# this is python
# is python script

print("3번 문제")
n_gram = input("문장 입력: ")
n = int(input("숫자 입력: "))

n_gram_text = n_gram.split()

for i in range(len(n_gram_text)-n+1):
    print(*n_gram_text[i:i+n])

'''
참고수식_선생님 답안
input3 = 'this is python script / 3'
input_s = input2.split(' / ')
print(input_s) #.strip()

words = input_s.split()
n = int(input_s[1])
print(words,n)

for i in range(len(words) -n + 1):
    for j in range(n):
        print(words[i+j], end="")
    print()
'''

# 문제4) 파일에서 회문만 골라내기
# words.txt 파일에 단어를 한 줄에 하나씩 저장한 뒤
# 파일을 읽어서 회문인 단어만 출력하세요. (회문 : 거꾸로 읽어도 똑같은 단어)

# words.txt 파일은 아래 코드를 실행하여 생성하세요.
with open('words.txt', 'w', encoding='utf-8') as f:
    f.write('apache\ndecal\ndid\nneep\nnoon\nrefer\nriver\n')

# import os
# print("현재 작업 폴더:", os.getcwd())
# print("파일 생성 여부:", os.path.exists('words.txt'))

print("4번 문제")
with open('words.txt', 'r', encoding='utf-8') as f:
    words = f.readlines()

for word in words:
    word = word.strip()

    if word == word[::-1]:
        print(word)

'''
참고수식_선생님 답안

'''