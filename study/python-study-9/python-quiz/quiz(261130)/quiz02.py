# [파이썬 퀴즈11 - 딕셔너리/세트]

# 문제1)
# 영어 문장을 입력 받아서 각 알파벳이 몇 번 나오는지 딕셔너리로 세고
# 많이 나온 순서대로 상위 3개를 출력하세요. (공백, 문장부호 제외 / 소문자로 통일)

# 테스트 문장
# Better late than never, but never late is better.
# e 10, t 8, r 4

print("1번 문제")
en_text = 'Better late than never, but never late is better.'

en_text = en_text.lower()
count = {}

for i in en_text:
    if i.isalpha():
        if i in count:
            count[i] += 1
        else:
            count[i] = 1
sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=True)
print("top3:")
for i, num in sorted_count[:3]:
    print(f'{i}: {num}')    
print('-'*50)

'''
참고수식_선생님 답안
input_1 = 'Better late than never, but never late is better.'
dict1 = {}
input_1 = input_1.replace(' ','').replace('.', '').lower()
print(input_1)
for s in input_1:
    dict1[s] = dict1.get(s,0) + 1
print(dict1)
dict1_sorted = sorted(dict1.itmes(), key=lambda kv : kv[1], reverse=True)
print(dict1_sorted)
print(dict1_sorted[:3])
'''

# 문제2)
# maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
# - 평균 점수를 출력하세요.
# - 90점 이상인 과목만 딕셔너리 표현식으로 만들어 출력하세요.

print("2번 문제")
maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
print(sum(maria.values()) / 4)

result = {subject: score for subject, score in maria.items() if score >= 90}
print("90점 이상 과목", result)
print('-'*50)

'''
참고수식_선생님 답안
maria = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
print(sum (maria.values()) / len(maria) )

total_2 = 0
for k in maria:
    totla_2 = totla_2 + maria[k]
print(totla_2 / len(maria))

maria_90 = {k:v for k, v in maria.items() if v >=90}
print(maria_90)
'''

# 문제3)
# 두 사람의 관심사를 각각 콤마로 입력 받아서
# - 공통 관심사
# - 전체 관심사(중복 없이, 가나다 순 정렬)
# 를 출력하세요.

# 1번사람취미 : 등산, 사진, 등산, 캠핑
# 2번사람취미 : 캠핑, 낚시, 사진, 캠핑.

print("3번 문제")

person1 = input("1번 사람 취미: ")
person2 = input("2번 사람 취미: ")

set1 = set(item.strip() for item in person1.split(','))
set2 = set(item.strip() for item in person2.split(','))

interset = set1 & set2 #교집합
total = set1 | set2 #합집합

print("공통관심사:", sorted(interset))
print("전체 관심사:", sorted(total))
print('-'*50)

'''
참고수식_선생님 답안
hobby1 = '등산, 사진, 등산, 캠핑'
hobby2 = '캠핑, 낚시, 사진, 캠핑'

hb1 = set(hobby1.replace(' ','').split(','))
hb2 = set(hobby2.replace(' ','').split(','))
print(hb1, hb2)

print("공통 관심사: ", hb1 & hb2) #교집합
print("전체 관심사: ", sorted(hb1 | hb2)) #합집합
'''

# 문제4)
# 간단한 영단어장
# words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}
# 영단어를 입력하면 뜻을 출력하고, 없는 단어면 뜻을 입력 받아 단어장에 추가하세요.
# 'q' 입력 시 종료하고 전체 단어장을 출력합니다.

print("4번 문제")
words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}

while True:
    word = input("영단어 입력(q입력시 종료): ")
    if word == 'q':
        break
    if word in words:
        print("뜻:", words[word])
    else:
        meaning = input("뜻 입력: ")
        words[word] = meaning
        print("단어장 추가!")
print("전체 단어장:", words)

'''
참고수식_선생님 답안
words = {'apple': '사과', 'banana': '바나나', 'cherry': '체리'}

while True:
    inp = input("영단어 입력(q:종료)) : ")

    if inp == 'q':
        print(words)
        break

    if inp in words #입력한 값이 words 키에 있느냐
        print(words[inp])
    else:
        value = input("해당 단어의 뜻을 입력 : ")
        words[inp] = value
'''
