# 1 사칙연산 계산기
print("====1번====")
a = 17
b = 5
print(a + b)  # 22
print(a - b)  # 12
print(a * b)  # 85
print(a / b)  # 3.4
print(a // b)  # 3
print(a % b)  # 2
print(a**b)


# 2 평균과 도형 계산
print("====2번====")

c = 12
d = 5
e = 9

avg = (12 + 5 + 9) / 3
area_c = c**2
area_d = d**2
area_e = e**2
volume = c * d * e

print("평균:", avg, "넓이:", area_c, area_d, area_e, "부피:", volume)


# 3 비교 연산 출력
print("====3번====")
print(3 == 5)  # F
print("3" == "3")  # T
print(3 != 5)  # T
print(3 > 5)  # F
print(3 < 5)  # T
print(4 >= 4)  # T
print(4 > 4)  # F
print(7 < 7)  # F
print(7 <= 7)  # T


# 4 정상범위와 다중센서 판정
print("====4번====")
temp = 85
is_temp_ok = 60 <= temp <= 90
print("온도정상", is_temp_ok)

pressure = 5
is_pressure_ok = 3 <= pressure <= 7
print("압력정상", is_pressure_ok)

print("모두정상", is_temp_ok and is_pressure_ok)


# 5 복합 할당으로 재고 추적
print("====5번====")
load = 100
print(load)
load += 50
print(load)
load -= 30
print(load)
load += 5
print(load)

# 6 설비 지표 계산
print("====6번====")

total_count = 500
abnormal_count = 23

oper_hour = 21
total_hour = 24


print("불량률", abnormal_count / total_count * 100, "%")
print("가동률", oper_hour / total_hour * 100, "%")


# 7 시간 변환
print("====7번====")
hours = 500 // 60
minutes = 500 % 60

print(hours, "시간", minutes, "분")
