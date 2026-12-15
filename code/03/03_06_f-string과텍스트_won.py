# 1
print("===1번===")

name_pump = "PUMP_A"
temp = 87

print(f"설비 {name_pump}, 온도{87}")

# 2
print("===2번===")
num_1 = 56
num_2 = 89
num_3 = 95

print(f"{(56+89+95)/3}")

# 3
print("===3번===")
measure = 87.456
print(f"{measure:.1f}, {measure:.2f}")

# 4
print("===4번===")
string = " 5 , sensor_2 , WARNING , 0.78912"
str_spl_string = string.strip().split(",")
sensor = str_spl_string[1].strip()
warning = str_spl_string[2].strip().lower()
value = float(str_spl_string[3].strip())
print(f"[센서 {sensor}] 상태 {warning}, 측정값 {value:.2f}")
