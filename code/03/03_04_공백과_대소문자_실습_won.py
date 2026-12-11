print("===1번===")


ready = "ready"
READY = ready.upper()
print(READY)


print("===2번===")

WARNING = "WARNING"
warning = WARNING.lower()
print(warning)


print("===3번===")

name = "kim chul soo"
print(name.title())


print("===4번===")


Fault = "Fault"
FAULT = "FAULT"
print(Fault == FAULT)
print(Fault.lower() == FAULT.lower())

print("===5번===")

ABC = "ABC"
abc = "abc"
Abc = "Abc"

print("ABC: ", ABC.isupper(), ABC.islower())
print("abc: ", abc.isupper(), abc.islower())
print("Abc: ", Abc.isupper(), Abc.islower())


print("===6번===")
file = "Sensor_LOG.CSV"
file_lower = file.lower()

print(file_lower.startswith("sensor"), file_lower.endswith(".csv"))


print("===7번===")
message = " 가동중 "
strip_message = message.strip()
print("[" + strip_message + "]")


print("===8번===")
text = "대기"
lstrip_text = text.lstrip()
rstrip_text = text.rstrip()
print("[" + lstrip_text + "]" + "[" + rstrip_text + "]")


print("===9번===")

warn = "***경고***"
strip_warn = warn.strip("*")
print(strip_warn)


print("===10번===")

WARNING_vac = " WARNING "
print(WARNING_vac.strip().lower())


print("===11번===")
alarm = "  경보  "
strip_alarm = alarm.strip()
print("[" + alarm + "]")
print("[" + strip_alarm + "]")
