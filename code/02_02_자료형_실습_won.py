# 1 여러 자료형 변수 만들기
print("1번")
count = 1
temp = 25.0
name = "온도"
is_ok = True

print(count, temp, name, is_ok)

# type()으로 자료형 확인하기
print("2번")
print(type(count))  # int
print(type(temp))  # float
print(type(name))  # str
print(type(is_ok))  # bool


# 자료형 맞히기 퀴즈
print("3번")
a = 10  # int
b = 100.0  # float
c = "100"  # str

print(type(a))
print(type(b))
print(type(c))


# 문자열 숫자와 숫자 비교하기
print("4번")
print(1 + 1)  # 숫자(int, float) 사칙연산 가능
print("1" + "1")  # 문자열은 더하면 그냥 붙이기
# print("12" + 12) #! 문자열과 숫자는 더할 수 없음


# bool값 만들어 확인하기
print("5번")
print(3 > 2)  # True
print(5 == 5)  # True
print(type(3 > 2))  # bool


# 변수의 자료형 변경하기
print("6번")
x = 10
print(type(x))  # int
x = 10.0
print(type(x))  # float


# 직접 자료형 표현하기
print("7번")
device_temp = 25.1
check_count = 5
device_name = "온도 센서1"
is_normal = True
print(type(device_temp))  # float
print(type(check_count))  # int
print(type(device_name))  # str
print(type(is_normal))  # bool
