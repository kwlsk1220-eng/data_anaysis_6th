# ? 1. 길이 재기
print("=====1번=====")
phone_number = "01012345678"
print(len(phone_number))  # 11

# ? 2. 포함 확인하기
print("=====2번=====")
message = "설비 고장 발생"
print("고장" in message)  # True
print("정상" in message)  # False

# ? 3. 개수 세기
print("=====3번=====")
code = "sensor-01-temp"
print(code.count("-"))  # 2

# ? 4. 위치 찾기
print("=====4번=====")
text = "temp_2024"
print(text.find("_"))  # 4
print(text.find("-"))  # -1
print(text.index("_"))  # 4

# ? 5. 시작과 끝 확인하기
print("=====5번=====")
file_name = "sensor_log.csv"
print(file_name.startswith("sensor"), file_name.endswith(".csv"))  # True True

# ? 6. 대소문자 구분 비교하기
print("=====6번=====")
status = "WARNING"
print(status == "WARNING")  # True
print(status == "warning")  # False
