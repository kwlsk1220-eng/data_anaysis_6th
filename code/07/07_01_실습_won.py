# # 1
# def start():
#     print("점검을 시작합니다")


# start()
# start()


## 2

# print("압축기A 온도 확인 중")
# print("결과를 기록합니다")
# print("펌프1 온도 확인 중")
# print("결과를 기록합니다")

# sensor = ["압축기A", "펌프1"]


# def check_message():
#     print(f"""온도 확인 중
# 결과를 기록합니다""")


# for i in sensor:
#     print(i), check_message()


# # 3
# def hello():
#     print("안녕하세요")


# hello()
# hello()


# # 4
# sensor = ["압축기A", "펌프1"]


# def check_message():
#     print(f"""온도 확인 중
# 결과를 기록합니다""")


# def print_line():
#     print("-" * 20)


# for i in sensor:
#     print(i), check_message(), print_line()


# # -----------------------------------------

# #1

# def start_message(sensor_name):
#     print(f"{sensor_name} 점검 시작")


# start_message("압축기A")
# start_message("펌프1")


# # 2
# def indicate_temp(sensor, temp):
#     print(f"{sensor} {temp}도")


# indicate_temp("모터", 78)
# indicate_temp("펌프", 92)


# # 3
# def sensor_temp(sensor, temp):
#     print(f"{sensor} {temp}")


# sensor_temp(sensor="모터", temp=78)
# sensor_temp(sensor="펌프", temp=92)


# # 4
# def calcul_avg(value_1, value_2):
#     return (value_1 + value_2) / 2


# avg = calcul_avg(value_1=61, value_2=74)
# avg_2 = calcul_avg(value_1=48, value_2=avg)

# print(avg, avg_2)


# 5
list = [87, 51, 35, 64, 21]


def calc_value(value_list):
    return min(value_list), max(value_list), sum(value_list) / len(value_list)


minium, maximum, average = calc_value(value_list=list)

print(minium, maximum, average)
