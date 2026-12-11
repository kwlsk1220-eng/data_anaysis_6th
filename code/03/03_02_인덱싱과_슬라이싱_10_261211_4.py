text = "PYTHON"
text_ko = "프로그래밍 언어 파이썬"

# Indexing
print("=====인덱싱=====")
print("첫 번째 인덱스:", text[0])
print("마지막 인덱스:", text[5])
print("음수 인덱스:", text_ko[-1])
# print(text[6]) #! 인덱스 범위를 벗어나면 IndexError 발생

# Slicing
print("=====슬라이싱=====")
# * 시작 인덱스(0)부터 끝 인덱스(4) 직전까지
print(text[0:4])  # PYTH

# * 시작 인덱스를 생략하면 처음(0)부터
print(text[:2])  # PY

# * 끝 인덱스를 생략하면 마지막(-1)까지
print(text[3:])  # HON

# * 음수 인덱스로 슬라이싱 (방향성이 아니라 시작(끝) 지점을 결정함)
print(text_ko[-3:])  # 파이썬
print(text_ko[:-5])  # 프로그래밍 언

# * step
print(text_ko[0:3:1])  # 프로그
print(text_ko[::3])  # 프래언파
print(text_ko[::-1])  # 썬이파 어언 밍래그로프
