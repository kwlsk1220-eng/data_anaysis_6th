# ? 1. 대문자로 바꾸기
print("====1번====")
text = "ready"
uppered_text = text.upper()
print(uppered_text)

# ? 2. 소문자로 바꾸기
print("====2번====")
text = "WARNING"
lowered_text = text.lower()
print(lowered_text)

# ? 3. 단어 첫 글자 대문자로 만들기
print("====3번====")
name = "kim chul soo"
titled_name = name.title()
print(titled_name)

# ? 4. 대소문자 무시하고 비교하기
print("====4번====")
status_1 = "Fault"
status_2 = "FAULT"
print("그대로 비교:", status_1 == status_2)  # False
print("lower 적용 비교:", status_1.lower() == status_2.lower())  # True

# ? 5. 대문자인지 소문자인지 검사하기
print("====5번====")
uppered = "ABC"
lowered = "abc"
mixed = "Abc"
print("ABC:", uppered.isupper(), uppered.islower())  # True, False
print("abc:", lowered.isupper(), lowered.islower())  # False, True
print("Abc:", mixed.isupper(), mixed.islower())  # False, False

# ? 6. 파일명 규칙 한번에 점검하기
print("====6번====")
file_name = "Sensor_LOG.CSV"
lowered_file_name = file_name.lower()
print(
    lowered_file_name.startswith("sensor"), lowered_file_name.endswith(".csv")
)  #  True True

# ? 7. 앞뒤 공백 제거하기
print("====7번====")
status = " 가동중 "
print("[" + status.strip() + "]")

# ? 8. 한 쪽 공백만 제거하기
print("====8번====")
wait = " 대기 "
print("[" + wait.lstrip() + "]")
print("[" + wait.rstrip() + "]")

# ? 9. 특정 문자 제거하기
print("====9번====")
warning = "***경고***"
print(warning.strip("*"))

# ? 10. 메서드 이어 붙이기
print("====10번====")
dirty_warning = " WARNING "
print(dirty_warning.lower().strip())

# ? 11. 결과를 변수에 다시 저장하기
print("====11번====")
warning_ = " 경보 "
stripped_warning = warning_.strip()
print("[" + warning_ + "]")
print("[" + stripped_warning + "]")
