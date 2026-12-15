# ? 1. 나만의 데이터 리스트 만들기
print("=====1번=====")
temps = [25, 26, 24, 27, 26]
print(temps, len(temps))  # 5

empty = []
print(len(empty))  # 0

# ? 2. 인덱스로 값 꺼내기
print("=====2번=====")
temps = [22, 24, 27, 29, 26, 23]
print(temps[0], temps[2], temps[-1])  # 22 27 23

# ? 3. 인덱스로 꺼낸 값 계산하기
print("=====3번=====")
output = [120, 95, 130, 110, 88, 102]
first = output[0]
last = output[-1]
print(first + last)
print((first + last) / 2)

# ? 4. 슬라이싱으로 구간 자르기
print("=====4번=====")
temps = [22, 24, 27, 29, 26, 23, 25, 28, 30, 21]
front = temps[:3]  # [22, 24, 27]
back = temps[-3:]  # [28, 30, 21]
print(len(front), len(back))  # 3 3

#! extend 메서드는 결과를 반환하지 않기 때문에 NoneType.
#! 따라서 길이를 잴 수 없으므로 에러 발생.
# print(len(front.extend(back)))

# extend 메서드의 결과를 명시적으로 체크
result = front.extend(back)  # front => [22, 24, 27, 28, 30, 21]
print(result)
print(type(result))
print(len(front))  # 6

# ? 5. 데이터를 두 구간으로 나누기
print("=====5번=====")
hours = [3, 4, 5, 6, 5, 4, 6, 7, 8, 7, 5, 3]
first = hours[:6]  # [3, 4, 5, 6, 5, 4]
second = hours[6:]  # [6, 7, 8, 7, 5, 3]
print(len(first), len(second))

# ? 6. 값 찾아 바꾸기
print("=====6번=====")
temps = [25, 26, 240, 28, 27]
print(240 in temps)  # True
temps[temps.index(240)] = 24
print(temps)
print(240 in temps)  # False

# ? 7. 측정값 추가하기
print("=====7번=====")
temps = []
temps.append(30)
print(temps)
temps.insert(0, 28)
print(temps)
temps.extend([31, 32])
print(temps)  # [28, 30, 31, 32]

# ? 8. 잘못된 값 제거하기
print("=====8번=====")
temps = [25, 26, 999, 24, 28, 26]
temps.remove(999)
print(temps)  # [25, 26, 24, 28, 26]
x = temps.pop(1)  # [25, 24, 28, 26]
print(x)  # 26
del temps[0]
print(temps)  # [24, 28, 26]

# ? 9. 정렬하고 탐색하기
print("=====9번=====")
temps = [27, 24, 30, 22, 26, 24, 28]
temps.sort()  # 오름차순으로 정렬
print(temps)
temps.reverse()  # 리스트 뒤집기
print(temps)
print(temps.count(24))  # 2
print(temps.index(24))  # 4
