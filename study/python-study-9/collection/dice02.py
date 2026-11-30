# 딕셔너리 응용
x = {'a':10, 'b':20}

x ['c'] = 30
x ['a'] = 11
print(x)

# 추가 수정함수
x.setdefault('d') #key값 추가 vlaue:None
x.setdefault('e', 50) #key, value
x.setdefault('c', 33) #해당하는 키가 없을때 추가
print(x)

x.update(a=111) #값 수정
x.update({'b':22, 'c':36}) #값 여러개 수정
print(x)

# 삭제
print(x.pop('a'))
print(x)
print(x.pop('j', 0)) #해당 키값이 없는경우, 뒤에 있는 default 값으로 표시
print(x)
del x['e']
print(x)

# key value 접근
x = {'a':10, 'b':20,'c':30,'d':40}
print(x.keys())
print(x.values())
print(x.items())
print(list(x.keys()))

for key in list(x.keys()):
    print(f'{key} : {x[key]}')

# 반복문으로 dict 접근
for key in x: #기본 키값 반복
    print(key)
for key, value in x.items():
    print(key, value)

for value in x.values():
    print(value, end=' ')
print()

# 딕셔너리 표현식
keys = ['a', 'b', 'c', 'd']
d1 = {key: 0 for key in keys}
print(d1)

d2 = {key:value for key, value in x.items() if value>=20}
print(d2)

d3 = {value:key for key, value in x.items() if value>=20}
print(d3)

text = 'banana apple banana kiwi apple banana'
counter = {}
for word in text.split():
    if word in counter:
        counter[word] += 1 #기존 단어가 있으면 +1
    else:
        counter[word] = 1 
print(counter)

counter2 = {}
for word in text.split():
    counter2[word] = counter2.get(word,0) +1 #get(키값, default값)
print(counter2)

# 텍스트 알파벳 단위로 갯수 세기
replace_text = text.replace(' ', '')
print(replace_text)

counter3 = {}
for s in replace_text:
    # print(s)
    counter3[s] = counter3.get(s,0) +1
print(counter3)

# 값 기준 정렬
print(sorted(counter.items(), key=lambda kv: kv[1], reverse=True) )

# 중첩
terrestrial_planet = {
    'Mercury': {'mean_radius': 2439.7, 'mass': 3.3022E+23, 'orbital_period': 87.969},
    'Venus': {'mean_radius': 6051.8, 'mass': 4.8676E+24, 'orbital_period': 224.70069},
    'Earth': {'mean_radius': 6371.0, 'mass': 5.97219E+24, 'orbital_period': 365.25641},
}
print(terrestrial_planet['Earth']['orbital_period'])
for key, value in terrestrial_planet.items():
    print(key,value)
    print(value['mean_radius'], value['mass'])

users = [
    {'name':'홍길동', 'age':25},
    {'name':'단군', 'age':900}
]

print(users[0]['age'])
for u in users:
    print(u['name'], u['age'])

# 복사
print(x)

y = x
z = x.copy()
x['a'] = 99

print(x,y,z)

x = {'a':10, 'b':20,'c':30,'d':[40,50]}

y = x
z = x.copy()
x['d'][0] = 444
print(x,y,z)

import copy
x = {'a':10, 'b':20,'c':30,'d':[40,50]}

y = x
z = x.copy()
q = copy.deepcopy(x)

x['d'][0] = 444
print(x,y,z,q)