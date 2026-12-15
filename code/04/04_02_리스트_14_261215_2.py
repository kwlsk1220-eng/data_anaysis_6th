# 리스트 생성
temps = [25, 26, 24, 28, 27]

# 리스트에는 다양한 객체들을 넣을 수 있다.
examples = [25, "펌프", [26, 28], (12, 34), {"상태": "정상"}, print]
print(examples)

# 리스트의 길이
empty = []
print(len(temps), len(examples), len(empty))

# 인덱싱과 슬라이싱
print(temps[0])  # 25
print(temps[2])  # 24
print(temps[-2])  # 28
# print(temps[5])  #! 범위를 벗어난 인덱스는 에러

# [25, 26, 24, 28, 27]
print(temps[1:4])  # [26, 24, 28]
print(temps[:3])  # [25, 26, 24]
print(temps[2:])  # [24, 28, 27]
print(temps[:])  # [25, 26, 24, 28, 27]
print(temps[1:-1])  # [26, 24, 28]
print(temps[1:4:2])  # [26, 28]

# 리스트 값 바꾸기
temps[2] = 99
print(temps)

# in (값이 들어있는 지 확인)
print(99 in temps)
print(99 not in temps)

# append() 맨 뒤에 값 추가
temps = [25, 26, 24]
temps.append(28)
temps.append(27)
print(temps)  # [25, 26, 24, 28, 27]

# insert() 원하는 위치에 값 삽입
temps.insert(3, 99)
print(temps)  # [25, 26, 24, 99, 28, 27]

# extend() 리스트 이어붙이기
temps_2 = [34, 12, 56, 48]
temps.extend(temps_2)
print(temps)  # [25, 26, 24, 99, 28, 27, 34, 12, 56, 48]

# append()와 extend()의 차이
list_1 = [4, 3, 5, 4]
list_2 = [5, 8]
list_1.append(list_2)  # [4, 3, 5, 4, [5, 8]]
print("append:", list_1)

list_1 = [4, 3, 5, 4]
list_1.extend(list_2)  # [4, 3, 5, 4, 5, 8]
print("extend:", list_1)

# remove() 해당되는 첫 번째 값을 제거
machines = ["펌프", "모터", "압축기", "모터"]
machines.remove("모터")
print(machines)

# pop() 인덱스로 꺼내기
temps = [25, 26, 24, 28, 27]
popped = temps.pop(2)
print(popped)  # 24
print(temps)  # [25, 26, 28, 27]

# 리스트 원소 삭제하기
temps = [25, 26, 24, 28, 27]
del temps[2]
print(temps)  # [25, 26, 28, 27]

del temps[2:]
print(temps)  # [25, 26]

# sort() 정렬하기
numbers = [6, 4, 3, 8, 1, 9]
numbers.sort()
print(numbers)  # [1, 3, 4, 6, 8, 9]

numbers.sort(reverse=True)
print(numbers)  # [9, 8, 6, 4, 3, 1]

# reverse() 순서 뒤집기
numbers = [6, 4, 3, 8, 1, 9]
numbers.reverse()
print(numbers)  # [9, 1, 8, 3, 4, 6]

# count() 값이 몇 개 들어있는지
results = ["정상", "이상", "정상", "정상", "이상"]
print(results.count("정상"))  # 3

# index() 찾는 값이 처음 나오는 인덱스
print(results.index("이상"))  # 1
# results.index("normal")  #! 없는 값은 에러
