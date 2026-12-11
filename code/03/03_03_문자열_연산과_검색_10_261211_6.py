# 문자열 연산
# * +는 문자열 이어붙이기
# * *는 문자열 반복
print("안녕" + "하세요")  # 안녕하세요
print("안녕" * 5)  # 안녕안녕안녕안녕안녕
print("hello" == "Hello")  # False
print("hello" != "Hello")  # True

# len() 함수
greeting = "안녕하세요! 반갑습니다."
print(len(greeting))  # 13
print(len(""))  # 0
print(len(" "))  # 1

# in / not in 연산자
warning = "WARNING!!!!"
print("WARNING" in warning)  # True
print("경고" in warning)  # False

print("WARNING" not in warning)  # False
print("경고" not in warning)  # True

# count() 메서드
banana = "banana"
print(banana.count("a"))  # 3
print(banana.count("z"))  # 0

# find(), index() 메서드
email = "hong@company.com"
print(email.find("@"))  # 4
print(email.find("c"))  # 5
print(email.find("!"))  # find는 찾지 못하면 -1

print(email.index("@"))  # 4
print(email.index("c"))  # 5
# print(email.index("!"))  #! index는 찾지 못하면 에러

# statswith(), endswith() 메서드
eq_code = "EQP-001"
print(eq_code.startswith("EQP"))  # True
print(eq_code.startswith("EQP-0"))  # True
print(eq_code.startswith("QQQ"))  # False

print(eq_code.endswith("001"))  # True
print(eq_code.endswith("010"))  # False
