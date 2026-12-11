# ? 1. 산술연산 계산기
print("=====1번=====")
a, b = 17, 5
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a**b)

# ? 2. 평균과 도형 계산
print("=====2번=====")
score_a, score_b, score_c = 100, 60, 93
score_avg = (score_a + score_b + score_c) / 3
print("평균:", score_avg)

square_width = 7
print("정사각형 넓이:", square_width**2)

width, length, height = 3, 4, 5
print("직육면체 부피:", width * length * height)

# ? 3. 비교 연산 출력
print("=====3번=====")
print("hello" == "hello")  # True
print("hello" != "hello")  # False
print(4 > 2)  # True
print(3 < 7)  # True
print(4 >= 2)  # True
print(4 <= 2)  # False

# ? 4. 정상범위와 다중센서 판정
print("=====4번=====")
temp = 85
is_temp_ok = 60 <= temp <= 90  # temp >= 60 and temp <= 90
print("온도정상", is_temp_ok)

pres = 5
is_pres_ok = 3 <= pres <= 7
print("압력정상", is_pres_ok)

print("모두정상", is_temp_ok and is_pres_ok)

# ? 5. 복합 할당으로 재고 추적
print("=====5번=====")
stock = 100
print(stock)  # 100

stock += 50
print(stock)  # 150

stock -= 30
print(stock)  # 120

stock += 5
print(stock)  # 125

# ? 6. 설비 지표 계산
print("=====6번=====")
total_production = 500
faulty = 23
print("불량률", faulty / total_production * 100, "%")

operation_time = 21
total_time = 24
print("가동률", operation_time / total_time * 100, "%")

# ? 7. 시간 변환
print("=====7번=====")
operation_minutes = 500
hours = 500 // 60
minutes = 500 % 60
print(hours, "시간", minutes, "분")
