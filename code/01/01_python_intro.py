# ? 1. 다음 내용이 터미널에 출력되도록 코드를 작성하세요.
# ** 평균과 변화량 계산은 직접 하지 말고, 컴퓨터에게 맡기세요.
# ** 아래에 코드를 작성하고 실행한 뒤, 위의 예상 출력과 비교하세요.
# ** 코드를 설명하는 주석을 짧게 남겨보세요.
# =======설비 점검 결과=======
# 측정된 온도(°C): 70 72 71 86
# 이상값: 86
# 정상 온도 평균: 71.0
# 이상값의 온도 변화량: 15.0
# ============================

# 설비 점검 결과
print("=======설비 점검 결과=======")
print("측정된 온도(°C):", 70, 72, 71, 86)  # 측정 온도
print("이상값:", 86)  # 이상값
print("정상 온도 평균:", (70 + 72 + 71) / 3)  # 평균 계산 결과 71.0
print("이상값의 온도 변화량:", 86 - (70 + 72 + 71) / 3)  # 이상값-평균 15.0

# ? 2. 이 파일을 커밋하세요.
# ** 커밋을 설명하는 간단한 메시지도 남겨보세요.

# ? 3. 커밋을 깃허브와 동기화 하세요.
# ** 동기화를 완료하고 내 컴퓨터(local)와 깃허브(remote)의 커밋 내역을 직접 비교해보세요.

# 에러 발생시키고 고치기
# name error
print("error")

# sytax error
print("error")


# 실습
# 1
temperature = 30
# 2
print(temperature)
# 3
name = "센서 A"
# 4
print(name)


# 직접 변수 만들어 출력하기
# 1
my_number = 12
# 2
print(my_number)
# 3
mood = "보통"
# 4
print(mood)

# 나이, 점수, 개수를 변수로 표현
# 1
age = 25
# 2
label = "나이"
# 3
print(label)
# 4
print(age)

# 변수 값 바꿔가며 추적하기
# 1
x = 10
print(x)  # 10
# 2
x = x + 5
print(x)  # 15
# 3
x = x * 2
print(x)  # 30


# 두 변수 값 옮기고 바꾸기
# 1
a = 100
# 2
b = a  # 100
# 3
a = 999
# 4
print(a, b)  # 100, 999


# 일부러 오류 내고 고치기
# 1
temp = 25
print(temp)
# 2
score = 90
print(score)

# 주석으로 변수 설명 달기
# 1
temp2 = 25  # 온도(섭씨)
# temp2 = 100
# 2
count = 3  # 센서 개수
# 3
print(temp2)  # 25


# 값 예측 미니 퀴즈
# 1
x = 5
# 2
x = 10
# 3
x = x + 1  # 11
# 4
print(x)  # 11


# 정보 카드 만들기
# 1 자기소개 카드
# 2
name = "김원"
age = 25
city = "익산"
# 3
print("자기소개")
print(name), print(age), print(city)
print(name, age, city)


# 변수 이름 다듬기
# 1
temp = 1
device_temp = 2
sensor_count = 3
print(temp, device_temp, sensor_count)


# 변수 한 줄 만들기
# 1
x, y, z = 1, 2, 3
width, height = 4, 3
print(width, height)
