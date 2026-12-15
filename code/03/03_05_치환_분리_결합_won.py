message = "설비 정상 가동"
changed_message = message.replace("정상", "점검")
print(changed_message)


# 2
print("===2번===")
pump_info = "PUMP A 03"
split_pump_info = pump_info.split()
print(split_pump_info)


# 3
letter = "a,b,c,d"
split_letter = letter.split(",")
print(split_letter)

# 4

spl_letter_1 = letter.split(",", 1)
print(spl_letter_1)


# 5

date = "2025,01,15"
spl_date = date.split(",")
join_date = "-".join(spl_date)
print(join_date)

# 6

print("2025", "01", "25", sep="-")
print("2025", "01", "25", sep=",")

print("7")
# 7
date_1 = "2025/01/15"
spl_date_2 = date_1.split("/")
j_s_date_2 = "-".join(spl_date_2)
print(j_s_date_2)


# 8
text = "1, NORMAL ,25.3"
print(text.split(",")[1].strip().lower())
