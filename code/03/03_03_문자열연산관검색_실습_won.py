# 실습 1
print("===1번===")
phone_num = "01012345678"

print(len(phone_num))

# 실습 2
print("===2번===")

message = "설비 고장 발생"

print("고장" in message, "/", "정상" in message)


# 실습 3
print("===3번===")

message_2 = "sensor-01-temp"
print(message_2.count("-"))


# 실습 4
print("===4번===")
message_3 = "temp_2024"
print(message_3.find("_"), "/", message_3.find("z"))

# 실습 5
print("===5번===")

message_4 = "sensor_log.csv"
print(message_4.startswith("sensor"), "/", message_4.endswith(".csv"))

# 실습 6
print("===6번===")

label = "WARNING"
print(label == "WARNING", "/", label == "warning")
