# sensor = ("모터온도", 78)
# print(f"""{sensor[0]}
# {sensor[1]}""")

# i, t = sensor
# print(i, t)


# # 2
# sensors = [("온도", 80), ("온도", 91)]

# for name, value in sensors:
#     print(name, value)
#     if value > 90:
#         print(name, "경고")


# # 3
# list = [("온도1", 82, (8, 3)), ("온도2", 87, (1, 2))]
# for a, b, c in list:
#     print(f"{a} x:{c[0]} y:{c[1]}")
#     if c[0] <= 5:
#         print(a)

# # ? 4. 셋으로 중복 센서 제거하기

# logs = ["S01", "S02", "S01", "S03", "S02"]

# logs = set(logs)
# print(sorted(logs))

# # ? 5. 두 라인의 센서 구성 비교하기

# line_a = {"S01", "S02", "S03", "S05"}

# line_b = {"S03", "S04", "S05"}

# union = line_a.union(line_b)
# inter = line_a.intersection(line_b)
# diff_ab = line_a.difference(line_b)
# diff_ba = line_b.difference(line_a)

# print(f"공통: {inter} A만: {diff_ab} B만: {diff_ba}")

# # ? 6. 두 시점의 이벤트 센서 추적하기

# yesterday = {"S01", "S02", "S03"}

# today = {"S02", "S03", "S05"}

# only_today = today.difference(yesterday)
# both_day = today.intersection(yesterday)

# print(f"신규이상: {only_today} 지속이상: {both_day}")

# 06_02 딕셔너리

# # 1
# sensors = {"모터온도": 78, "진동": 0.5}
# sensors["압력"] = 1
# sensors["모터온도"] = 82


# print(f"""{sensors["모터온도"]}
# {sensors.get("측정횟수")}
# {"진동" in sensors}""")

# print(sensors)

# # 2
# new = {"모터온도": 78, "압력": 0.3, "측정횟수": 3}
# sensors.update(new)
# print(sensors)

# del sensors["측정횟수"]
# print(f'"센서 수: " {len(sensors)}')


# # 3
# sum_value = 0
# count_value = 0
# max_value = 0

# pressure = {"압력1": 0.7, "압력2": 0.4, "압력3": 0.5}
# for key, value in pressure.items():
#     sum_value += value
#     count_value += 1

#     if value > max_value:
#         max_value = value
#         max_key = key
# print(max_key, max_value)
# avg_value = sum_value / count_value
# print(f"평균: {avg_value}")


# # 4
# sensor_name = ["온도", "진동", "압력"]
# sensor_value = [78, 0.5, 95]
# sensors = dict(zip(sensor_name, sensor_value))

# for name, value in sensors.items():
#     print(name, value)


# # 5
# over_name = []
# pressure = {"압력1": 0.7, "압력2": 0.4, "압력3": 0.5}
# limit = {"압력1": 0.4, "압력2": 0.4, "압력3": 0.4}
# for name, value in pressure.items():
#     if value > limit[name]:
#         over_name.append(name)
# print(f"경고 센서: {over_name}")


# # 6
# plant = {
#     "1번모터": {"온도": 78, "상태": "정상"},
#     "2번펌프": {"압력": 95, "상태": "경고"},
# }

# print(plant["1번모터"]["온도"])

# for key, value in plant.items():
#     if value["상태"] == "경고":
#         print(f"{key} 점검필요")


# # 7
# list = ["온도,78.0","압력,95.0","진동,0.5"]

# dict_list = {}
# for spl_list in list:
#     name, value = spl_list.split(",")
#     value = float(value)
#     dict_list[name] = value

# print(dict_list)


# # 8
# sensor_data = {"온도": 85.0, "압력": 110.0, "진동": 91.5}
# limit = {"온도": 80.0, "압력": 100.0, "진동": 100.0}

# sum_data = sum(sensor_data.values())
# count_data = len(sensor_data.values())
# avg_data = sum_data / count_data
# print(f" 평균: {avg_data}")

# over_limit = set()
# for name, value in sensor_data.items():
#     if value > limit[name]:
#         over_limit.add(name)

# print(f"위험 센서: {sorted(over_limit)}")
