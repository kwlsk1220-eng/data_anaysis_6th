# # 1
# print("===1번===")
# N = int(input("N: "))

# # 1부터 N
# print("===전체===")
# for i in range(N):
#     print(i + 1)

# # 짝수
# print("===짝수===")
# for i in range(2, N + 1, 2):
#     print(i)

# # 역순
# print("===역순===")
# for i in range(N, 0, -1):
#     print(i)


# # 2
# print("===2번===")
# N = int(input("N: "))
# total = 0
# for i in range(1, N + 1):
#     total += i
# print("total: ", total)


# # 3
# print("===3번===")
# for i in range(2, 10):
#     for n in range(1, 10):
#         print(i, "x", n, "=", i * n)
#     print("===============")

# # 4
# print("===4번===")
# N = int(input("N: "))

# count_over_80 = 0
# for i in range(1, N + 1):
#     value = float(input(f"측정값{i}: "))
#     if value > 80:
#         count_over_80 += 1
# print("초과 개수: ", count_over_80)

# # 조건 만족 값 검색
# n = int(input("횟수: "))
# for i in range(n):
#     v = int(input("측정값: "))
#     if v > 80:
#         print(v, "발견")


# # 실습1

# goal = 7
# start = 0
# while start != goal:
#     start = int(input("정답을 입력하세요!: "))
# print("정답입니다!")


# # 실습2
# flag = False
# n = int(input("횟수: "))
# for i in range(n):
#     measure = int(input("측정값: "))
#     if measure > 80:
#         flag = True
#         break
# if flag:
#     print("발견")
# else:
#     print("없음")

# 반복문 안에서 조건 걸기

# temps = [25, 32, 28, 35, 27]
# for t in temps:
#     if t > 30:
#         print(t, "고온 주의")
# # 32 고온 주의 / 35 고온 주의


# temps = [25, 32, 28, 35, 19]
# for t in temps:  # temp를 읽다가
#     if t >= 30:  # 30 이상을 만나면
#         print(t, "고온")  # 고온 출력
#     elif t < 20:  # 20 이하를 만나면
#         print(t, "저온")  # 저온 출력


# temps = [25, 32, 28, 35, 27]
# biggest = temps[0]
# for t in temps:
#     if t > biggest:
#         biggest = t  # 더 크면 갱신
# print(biggest)
# # 35


# temps = [25, 32, 28, 35, 27]
# high = []
# for t in temps:
#     if t > 30:
#         high.append(t) #if에 맞는 t를 high에 넣어라
# print(high)
# # [32, 35]

# --------------------------------------
# # 05_03 실습
# # 1 조건에 맞는 값만 출력하기
# temps = [25, 32, 28, 35, 19, 31, 27]
# for i in temps:
#     if i >= 30:
#         print("고온: ", i)

# #2
# op_time = [3, 8, 12, 6, 10, 4, 9]
# for i in op_time:
#     if i >= 5 and i <= 10:
#         print(i)

# # 3
# temps = [25, 32, 28, 36, 19, 31, 27]
# total = 0
# count = 0
# for i in temps:
#     if i > 30:
#         total += i
#         count += 1
# print("고온 평균: ", total / count)


# # 4
# temps = [25, 32, 28, 35, 27, 31, 24, 33]
# new = []
# for i in temps:
#     if i > 30:
#         new.append(i)
# print(new, "개수:", "/", len(new))
# print(temps, new)


# # 5
# temp_C = [25, 26, 24, 28, 27]
# temp_F = []
# for i in temp_C:
#     i = i * 1.8 + 32
#     temp_F.append(i)
# print(temp_C, temp_F)

# # 6
# temps = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
# sum = 0

# high = []
# for i in temps:
#     sum += i
#     if i > 30:
#         high.append(i)

# sum_high = 0
# for t in high:
#     sum_high += t


# avg = sum / len(temps)
# avg_high = sum_high / len(high)

# print("전체 평균: ", avg, "고온 개수:", len(high), "고온 평균:", avg_high)

# # ---------------

# temps = [25, 32, 28, 35, 27, 31, 24, 33, 29, 36]
# sum = 0
# high_sum = 0
# high_count = 0

# for temp in temps:
#     sum += temp
#     if temp > 30:
#         high_sum += temp
#         high_count += 1

# print(
#     f"고온 평균: {sum/len(temps)} 고온 개수: {high_count} 고온 평균: {high_sum/high_count}"
# )
