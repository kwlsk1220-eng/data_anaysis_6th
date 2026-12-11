# 산술연산자
print(7 + 10)
print(7 - 10)
print(7 * 10)
print(7 / 10)
print(1230 // 60)  # 0~ 59 =>0, 60 -> 119 =-> 1, => 20분
print(1230 % 60)  # 0~59 => 30초
print(7**10)

# 산술연산자 우선순위 (수학과 같음)
# 괄호 -> *,/  -> +,-
print(2 + 3 * 4)  # 14
print((2 + 3) * 4)  # 20

# 온도 데이터 평균내서 저장
# 64, 83, 71, 77, 69
# * 연산을 변수에 저장해두면 나중에 편하게 사용할 수 있음
temp_avg = (64 + 83 + 71 + 77 + 69) / 5
print(temp_avg)
abnormal_temp = 100
print(abnormal_temp - temp_avg)

# 복합 할당 연산자
print("====score변화====")
score = 100
score += 10  # * score = score + 10과 완전히 같은 코드
print(score)  # 110
score -= 10
print(score)  # 100
score *= 100
print(score)  # 10000
score /= 25
print(score)  # 400.0
score //= 7
print(score)  # 57.0
score %= 5
print(score)  # 2.0

# 문자열 연결
print("안녕" + "하세요" + "!")

# 문자열 반복
print("안녕하세요" * 5)

# 비교연산자
print(5 == 5)  # 같다
print(5 != 5)  # 같지 않다
print(5 > 5)  # 크다 / 결과: False
print(5 >= 5)  # 크거나 같다 / 결과: True
print(5 < 5)  # 작다 / 결과: False
print(5 <= 5)  # 작거나 같다 / 결과: True

print("Apple" == "apple")  # False
print("Apple" != "apple")  # True
