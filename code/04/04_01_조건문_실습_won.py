# # 1
# age = int(input("나이를 입력해주세요: "))

# if age >= 19:
#     print("성인입니다")
# else:
#     print("미성년자입니다")


# # 2
# temp = float(input("측정 온도: "))

# if temp >= 80:
#     print("위험")
# elif temp > 60:
#     print("주의")

# else:
#     print("정상")


# 3

# 60 정상
# 61 주의
# 80 주의
# 81 위험

# 60 정상
# 61 주의
# 80 위험
# 81 위험

# # 4
# id = "admin"
# password = "1234"

# in_id = input("아이디를 입력하세요: ")
# in_password = input("비밀번호를 입력하세요: ")

# if id == in_id and password == in_password:
#     print("로그인 성공")

# else:
#     print("로그인 실패")


# # 5
# temp_value = float(input("온도: "))
# vib_value = float(input("진동: "))
# I_value = float(input("전류: "))

# if temp_value > 80 or vib_value > 4.0:
#     print("위험: 즉시 정지")

# elif I_value > 60 and temp_value > 70:
#     print("주의: 부하 점검")

# elif vib_value > 2.5:
#     print("주의: 진동 관찰")

# else:
#     print("정상")
# 이게 이 뜻이 맞나

# # 6
# # 70이상 모두 => 주의 출력 => 90이상에서 규칙과 다름

# temp = int(input("온도: "))

# if temp >= 90:
#     print("위험")
# elif temp >= 70:
#     print("주의")
# else:
#     print("정상")

# 7
log = input("로그: ").strip().upper()
is_st = log.startswith("ST=")

if is_st == False:
    print("형식 오류")
elif is_st == True:
    text = log[3:].strip()
    if text == "NORMAL":
        print("정상")
    elif text == "WARN" or text == "WARNING":
        print("주의")
    elif text == "":
        print("미입력")
    else:
        print("미등록")
