# 딕셔너리(dictionary) 기본 구조와 사용법
sensors = {"모터온도": 78, "진동": 0.5}
print(sensors)
print(type(sensors))
empty = {}  # 비어있는 중괄호는 딕셔너리
print(type(empty))

# 딕셔너리 조회
print(sensors["모터온도"])
print(sensors["진동"])
# print(sensors["안녕"])  #! 존재하지 않는 key는 에러 발생

# 딕셔너리 새 kv쌍 추가 및 수정
sensors["펌프압력"] = 95
sensors["모터온도"] = 90
print(sensors)

# 딕셔너리 kv쌍 삭제
del sensors["모터온도"]
print(sensors)

# get() 메서드
sensors = {"모터온도": 78, "진동": 0.5}
print(sensors.get("모터온도"))
print(sensors.get("유량"))  # 없는 key를 검색해도 에러 발생하지 않음
print(sensors.get("유량", 0))

# in 연산자
print("모터온도" in sensors)
print("유량" in sensors)

# keys(), values(), items()
sensors = {"모터온도": 78, "압력": 95}
print(list(sensors.keys()))
print(list(sensors.values()))
print(sum(sensors.values()))
print(list(sensors.items()))

for key, value in sensors.items():
    print(key, "측정값:", value)

# len()
print(len(sensors))


values = {"모터온도": 95, "압력": 88}
limits = {"모터온도": 90, "압력": 90}  # 기준값을 저장해둔 딕셔너리
# values 딕셔너리를 items 메서드를 활용해서 반복문에서 사용할 수 있게 튜플로 반환
for name, value in values.items():  # name, value로 튜플을 언패킹
    # values에서 key를 가져와 같은 key로 limits에서 기준값 가져오기
    if value > limits[name]:
        print(name, "경고")

# update()
sensors = {"모터온도": 78, "진동": 0.5}
new_data = {"모터온도": 80, "유량": 42}
sensors.update(new_data)
print(sensors)

# zip
keys = ["모터온도", "진동", "압력"]
values = [78, 0.5, 95]
print(dict(zip(keys, values)))

sensors = {"모터온도": [78, 79, 80]}
print(sensors["모터온도"][1])

plant = {
    "1번모터": {"온도": 78, "상태": "정상"},
    "2번펌프": {"압력": 95, "상태": "경고"},
}
print(plant["2번펌프"]["압력"])
