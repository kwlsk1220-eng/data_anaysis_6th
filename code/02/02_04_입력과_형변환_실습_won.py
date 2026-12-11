# # 1 이름 입력받아 인사 출력
# print("===1번===")
# name = input("이름을 입력해주세요: ")
# print("안녕하세요 " + name + "님!")


# # 2 숫자 입력받아 계산하기
# print("===2번===")
# birth_year = int(input("태어난 해:"))
# this_year = 2026
# age = this_year - birth_year
# print("나이:", age)


# # 3 여러 개의 값 입력받기
# print("===3번===")
# country = input("거주국가: ")
# city = input("도시: ")

# print(country + "의 " + city + "에서 거주하시는군요!")


# # 4 두 수 입력받아 사칙연산
# print("===4번===")
# number_1 = float(input("첫 번째 숫자: "))
# number_2 = float(input("두 번째 숫자: "))

# print("합", number_1 + number_2)
# print("차(1-2)", number_1 - number_2)
# print("차(2-1)", number_2 + number_1)
# print("곱", number_2 * number_1)
# print("제(1-2)", number_1 * number_2)
# print("제(2-1)", number_2 / number_1)

# 5 입력, 변환, 계산, 비교, 출력
print("===5번===")
score_1 = float(input("첫 번째 점수: "))
score_2 = float(input("두 번째 점수: "))
score_3 = float(input("세 번째 점수: "))

avg = (score_1 + score_2 + score_3) / 3
print("평균:", avg)
compare = 60
is_over = avg >= compare
print(is_over)
