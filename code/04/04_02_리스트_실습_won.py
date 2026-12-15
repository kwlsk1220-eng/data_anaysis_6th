# 1
print("===1번===")
temps = [25, 26, 24, 27, 26]
print(temps)
print(len(temps))  # 5
empty = []
print(len(empty))  # 0


# 2
print("===2번===")
temps = [22, 24, 27, 29, 26, 23]
print(temps[0], temps[2], temps[-1])

# 3
print("===3번===")
output = [120, 95, 130, 110, 88, 102]
first = output[0]
last = output[-1]
print(first + last)
print((first + last) / 2)

# 4
print("===4번===")
temps = [22, 24, 27, 29, 26, 23, 25, 28, 30, 21]
first_3 = temps[:3]
last_3 = temps[-3:]
print(first_3, last_3, len(first_3), len(last_3))

# 5
print("===5번===")
hours = [3, 4, 5, 6, 5, 4, 6, 7, 8, 7, 5, 3]
first = hours[:6]
second = hours[-6:]
print(len(first), len(second))


# 6
print("===6번===")
temps = [25, 26, 240, 28, 27]
print(240 in temps)

print(temps.index(240))
temps[2] = 24

print(temps)
print(240 in temps)

# 7
print("===7번===")
temps = []
temps.append(30)
print(temps)

temps.insert(0, 28)
print(temps)

temps.extend([31, 32])
print(temps)

# 8
print("===8번===")
temps = [25, 26, 999, 24, 28, 26]
temps.remove(999)
print(temps)
x = temps.pop(1)
print(x)
del temps[0]
print(temps)

# 9
print("===9번===")
temps = [27, 24, 30, 22, 26, 24, 28]
temps.sort()
print(temps)

temps.sort(reverse=True)
print(temps)
print(temps.count(24), temps.index(24))
