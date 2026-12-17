# ? 1. 딕셔너리 만들고 다루기
print("=====1번=====")
sensors = {"모터온도": 78, "진동": 0.5}
print(sensors["모터온도"])  # 78
sensors["모터온도"] = 70
sensors["압력"] = 95
print(sensors)
print(sensors.get("온도"))
print("진동" in sensors)

# ? 2. update로 여러 값 한번에 갱신하기
print("=====2번=====")
sensors = {"모터온도": 78, "진동": 0.5}
new_dict = {"진동": 55, "압력": 95}
sensors.update(new_dict)
print(sensors)
del sensors["모터온도"]
print(len(sensors))  # 2

# ? 3. 딕셔너리로 통계 내기
print("=====3번=====")
sensors = {"온도": 80, "진동": 55, "압력": 95}
avg = sum(sensors.values()) / len(sensors)

biggest_sensor = ""
biggest = 0
for key, value in sensors.items():
    if value > biggest:
        biggest = value
        biggest_sensor = key

print(f"""평균: {avg:.1f}
최댓값 센서: {biggest_sensor} {biggest}""")


# ? 4. zip으로 센서명-값 매핑하기
print("=====4번=====")
keys = ["온도", "진동", "압력"]
values = [78, 0.5, 95]

sensors = dict(zip(keys, values))
print(sensors)
for key, value in sensors.items():
    print(key, value)

# ? 5. 임계값으로 경고 센서 분류하기
print("=====5번=====")
values = {"온도": 95, "진동": 0.5, "압력": 88}
limits = {"온도": 90, "진동": 1.0, "압력": 90}

dangers = []
for key, value in values.items():
    if value > limits[key]:
        dangers.append(key)

print("경고 센서:", dangers)

# ? 6. 중첩 딕셔너리로 설비 관리하기
print("=====6번=====")
plant = {
    "1번모터": {"온도": 78, "상태": "정상"},
    "2번펌프": {"압력": 95, "상태": "경고"},
}

print(plant["2번펌프"]["압력"])

for key, value in plant.items():
    if value["상태"] == "경고":
        print(f"{key} 점검 필요")


# ? 7. 표 데이터를 딕셔너리로 변환하기
print("=====7번=====")
rows = ["온도,78", "압력,95", "진동,0.5"]

row_keys = []
row_values = []

for i in rows:
    texts = i.split(",")
    row_keys.append(texts[0])
    row_values.append(float(texts[1]))

print(dict(zip(row_keys, row_values)))


# ? 8. 센서 데이터 통합 정리
print("=====8번=====")
sensors = {"온도": 95, "압력": 96}
limits = {"온도": 90, "압력": 90}

print("평균:", sum(sensors.values()) / len(sensors))

dangers = set()
for key, value in sensors.items():
    if value > limits[key]:
        dangers.add(key)

print("위험 센서:", sorted(dangers))
