import os
import csv
import numpy as np

# path = os.path.join("data", "10_mct_tool.csv")

# with open(path, "r", encoding="utf-8") as f:
#     rows = list(csv.reader(f))
# col_6 = []
# for row in rows[1:]:
#     col_6.append(float(row[2]))

# # print(col_6)

# # temp = np.array(col_6)
# # print(temp)
# # print(temp * 1.8 + 32)

# # 10_01 실습 2. 전류 구간을 같은 간격의 값으로 채우기
# #
# # 1. 전류 구간의 시작값을 0, 끝값을 70으로 정하세요.
# # 2. 양 끝값을 포함해 같은 간격으로 놓인 값 8개를 NumPy 배열로 만드세요.
# # 3. 배열을 출력하고 이웃한 값의 차이가 모두 같은지 확인하세요.
# # 4. 마지막 값이 70인지 확인하세요.
# #
# # 예상 결과
# # [ 0. 10. 20. 30. 40. 50. 60. 70.]

# # 이 아래에 풀이를 작성하세요.

# I_value = np.linspace(0, 70, 8)
# print(I_value)

# # 10_01 실습 3. 측정 순번 배열 만들기
# #
# # 1. 측정 기록이 40개 있습니다. 각 기록의 인덱스는 0부터 39까지입니다.
# # 2. 첫 번째 기록부터 5칸씩 이동하며 점검할 인덱스를 배열로 만드세요.
# # 3. 배열을 출력하세요.
# # 4. 인덱스가 5씩 증가하고 끝값 40은 포함되지 않았는지 확인하세요.
# #
# # 예상 결과
# # [ 0  5 10 15 20 25 30 35]

# # 이 아래에 풀이를 작성하세요.

# record = np.arange(0, 40, 5)
# print(record)


# # 10_01 실습 4. 두 센서 표의 구조 확인하기
# #
# # 1. 아래는 1~4회 측정 기록입니다. 각 쌍의 첫 값은 온도, 둘째 값은 전류입니다.
# # 2. 한 행이 한 번의 측정을 나타내도록 2차원 배열을 만드세요.
# # 3. 배열의 속성을 이용해 차원 수와 형태를 차례로 출력하세요.
# # 4. 전체 원소 수를 출력하세요.
# # 5. 행 수와 열 수를 곱한 값이 전체 원소 수와 같은지 확인하세요.
# #
# # 예상 결과
# # 2
# # (4, 2)
# # 8

# pairs = [
#     [30, 15.44],
#     [30, 18.69],
#     [30, 62.48],
#     [30, 18.37],
# ]

# # 이 아래에 풀이를 작성하세요.
# record = np.array(pairs)
# print(
#     record.ndim,
#     record.shape,
#     record.size,
# )


# # 10_01 실습 5. 전류 자료형 확인하고 정수로 바꾸기
# #
# # 1. 1~4회에 측정한 전류를 NumPy 배열로 만드세요.
# # 2. 원본 배열의 자료형을 출력하세요.
# # 3. 소수 부분을 버린 정수 배열을 만들어 새 변수에 저장하세요.
# # 4. 정수 배열을 출력하고 두 번째 값 18.69가 어떻게 바뀌었는지 확인하세요.
# #
# # 예상 결과
# # float64
# # [15 18 62 18]

# current = [15.44, 18.69, 62.48, 18.37]

# # 이 아래에 풀이를 작성하세요.

# current_np = np.array(current)

# print(current_np.dtype)

# int_cur_np = current_np.astype(int)
# print(int_cur_np)


# # 10_01 실습 6. 사이클타임을 표 모양으로 정리하기
# #
# # 1. 아래 리스트에는 1~12회의 사이클타임이 측정 순서대로 들어 있습니다.
# # 2. 값 12개를 1차원 배열로 만드세요.
# # 3. 한 행에 연속한 측정값 4개가 오도록 3행 4열로 바꾸세요.
# # 4. 배열을 출력하고 모양을 바꾸기 전과 후의 원소 수가 같은지 확인하세요.
# #
# # 예상 결과
# # [[21156 15611 15633 15601]
# #  [15607 15557 15557 15636]
# #  [15600 15634 21207 15554]]

# cycle = [
#     21156,
#     15611,
#     15633,
#     15601,
#     15607,
#     15557,
#     15557,
#     15636,
#     15600,
#     15634,
#     21207,
#     15554,
# ]

# # 이 아래에 풀이를 작성하세요.

# cycle_np = np.array(cycle)
# cycle_np_3_4 = cycle_np.reshape(3, 4)
# print()
# print(cycle_np.size, cycle_np_3_4.size)


# # 10_01 실습 7. 세 센서 표로 정리하고 다시 펴기
# #
# # 1. 아래는 1~4회에 측정한 온도, 전류, 회전수를 차례로 이어 붙인 리스트입니다.
# # 2. 1차원 배열을 만든 뒤 한 행에 한 회차의 센서값 3개가 오도록 모양을 바꾸세요.
# # 3. 표를 출력하고 각 행에 온도, 전류, 회전수가 순서대로 담겼는지 확인하세요.
# # 4. 표를 다시 1차원 배열로 펼쳐 출력하고 처음과 값의 순서가 같은지 확인하세요.
# #
# # 예상 결과
# # [[  30.     15.44 4603.  ]
# #  [  30.     18.69 4603.  ]
# #  [  30.     62.48 4967.  ]
# #  [  30.     18.37 4603.  ]]
# #
# # [  30.     15.44 4603.     30.     18.69 4603.     30.     62.48
# #  4967.     30.     18.37 4603.  ]
# #
# # 1차원 배열도 길면 여러 줄에 걸쳐 표시될 수 있습니다.

# readings = [
#     30,
#     15.44,
#     4603,
#     30,
#     18.69,
#     4603,
#     30,
#     62.48,
#     4967,
#     30,
#     18.37,
#     4603,
# ]

# # 이 아래에 풀이를 작성하세요.

# readings_np = np.array(readings)
# readings_np_4_3 = readings_np.reshape(-1, 3)
# print(readings_np_4_3)

# print(readings_np_4_3.flatten())


# 10_02 실습 1. 특정 구간 꺼내기
#
# 1. 아래 배열에는 19~28회에 측정한 회전수 10개가 들어 있습니다.
# 2. 첫 값과 마지막 값을 한 줄에 출력하세요. 마지막 값은 배열 길이를 세지 않고 찾으세요.
# 3. 배열의 두 번째 값부터 네 번째 값까지 연속한 세 값을 출력하세요.
# 4. 첫 값부터 한 칸씩 건너뛰며 선택한 다섯 값을 출력하세요.
#
# 예상 결과
# 4603 4603
# [4603   58 4603]
# [4603   58 4603 4603 1217]

# rpm = np.array(
#     [
#         4603,
#         4603,
#         58,
#         4603,
#         4603,
#         1216,
#         4603,
#         4603,
#         1217,
#         4603,
#     ]
# )

# # 이 아래에 풀이를 작성하세요.

# print(rpm[0], rpm[-1], rpm[1:4], rpm[::2])


# 10_02 실습 2. 한 시점과 한 센서 따로 꺼내기
#
# 1. 표의 각 행은 1회, 21회, 24회, 38회 측정 기록입니다. 열 순서는 회전수, 토크입니다.
# 2. 표의 세 번째 행에 있는 두 값을 함께 꺼내세요.
# 3. 모든 행에서 회전수만 꺼내세요.
# 4. 모든 행에서 토크만 꺼내세요.
# 5. 세 결과를 차례로 출력하고 한 행과 한 열을 선택하는 방법을 비교하세요.
#
# 예상 결과
# [1216    1]
# [4603   58 1216 4967]
# [ 2  5  1 21]

# data = np.array(
#     [
#         [4603, 2],
#         [58, 5],
#         [1216, 1],
#         [4967, 21],
#     ]
# )

# # 이 아래에 풀이를 작성하세요.
# row_3 = data[2]
# rot = data[:, 0]
# torq = data[:, 1]
# print(row_3, rot, torq)


# 10_02 실습 3. 회전수를 0과 1 사이로 맞추기
#
# 1. 아래 배열에는 19~28회의 회전수 10개가 들어 있습니다.
# 2. 이 구간의 최솟값과 최댓값을 각각 구하세요.
# 3. 모든 측정값에서 최솟값을 빼세요.
# 4. 그 결과를 최댓값과 최솟값의 차이로 나누세요.
# 5. 소수 둘째 자리까지 반올림해 출력하고 0과 1이 모두 포함되는지 확인하세요.
#
# 예상 결과
# [1.   1.   0.   1.   1.   0.25 1.   1.   0.26 1.  ]

# rpm = np.array(
#     [
#         4603,
#         4603,
#         58,
#         4603,
#         4603,
#         1216,
#         4603,
#         4603,
#         1217,
#         4603,
#     ]
# )

# # 이 아래에 풀이를 작성하세요.

# min_val = rpm.min()
# max_val = rpm.max()

# scaled = (rpm - min_val) / (max_val - min_val)

# result = np.round(scaled, 2)
# print(result)


# 10_02 실습 4. 저회전 이상 시점 걸러내기
#
# 1. 두 배열은 31~40회의 회전수와 전류입니다. 같은 위치의 값은 같은 회차의 기록입니다.
# 2. 회전수가 2000 미만인 시점을 불리언 배열로 나타내세요.
# 3. 회전수가 2000 미만이거나 전류가 25를 초과하는 시점을 다른 불리언 배열로 나타내세요.
# 4. 각 조건에 대해 불리언 배열과 조건을 만족한 시점의 개수를 출력하세요.
# 5. 각 조건을 만족한 시점이 전체 10회에서 차지하는 비율을 백분율로 출력하세요.
#
# 예상 결과
# [False False  True False False False False False False False]
# 1 10.0
# [False False  True False False  True False  True False False]
# 3 30.0
#
# 각 배열 아래의 두 숫자는 차례로 건수와 백분율(%)입니다.

# rpm = np.array(
#     [
#         4603,
#         4603,
#         1241,
#         4603,
#         4603,
#         3143,
#         4603,
#         4967,
#         4603,
#         4987,
#     ]
# )
# amp = np.array(
#     [
#         18.48,
#         18.48,
#         36.33,
#         15.03,
#         19.17,
#         46.43,
#         17.09,
#         40.92,
#         18.45,
#         20.85,
#     ]
# )

# # 이 아래에 풀이를 작성하세요.
# rpm_fault = rpm < 2000
# rpm_amp_fault = (rpm < 2000) | (amp > 25)
# count_rpm_fault = sum(np.where(rpm_fault, 1, 0))
# count_rpm_amp_fault = sum(np.where(rpm_amp_fault, 1, 0))


# print(rpm_fault)

# print(count_rpm_fault, count_rpm_fault / len(rpm) * 100)

# print(rpm_amp_fault)

# print(count_rpm_amp_fault, count_rpm_amp_fault / len(rpm) * 100)
# ==>mean으로 할 수 있고 이것은 true의 비율

# 10_02 실습 5. 조건에 걸린 시점의 개수와 비율 세기
#
# 1. 아래 배열에는 1~10회에 측정한 토크가 들어 있습니다.
# 2. 각 토크가 10을 초과하는지 판단해 불리언 배열을 만드세요.
# 3. 불리언 배열의 합으로 조건을 만족한 시점의 개수를 구하세요.
# 4. 같은 배열의 평균으로 전체 10회 중 조건을 만족한 비율을 구하세요.
# 5. 개수와 비율을 차례로 출력하세요. 비율은 0과 1 사이의 값으로 표시하세요.
#    합과 평균을 구할 때 True가 어떤 숫자로 계산되는지 확인하세요.
#
# 예상 결과
# 2
# 0.2

# tq = np.array([2, 2, 21, 2, 3, 2, 2, 3, 2, 147])

# tq_fault = tq > 10
# count_fault = tq_fault.sum()
# avg_fault = tq_fault.mean()
# print(count_fault, avg_fault)


# 10_02 실습 6. 센서별 평균과 표준편차 구하기
#
# 1. 각 행은 1회, 3회, 10회, 21회 측정 기록입니다. 열 순서는 회전수, 토크입니다.
# 2. 네 번의 측정에 대해 센서별 평균이 나오도록 계산 방향을 지정하세요.
# 3. 같은 방향으로 센서별 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# 4. 평균과 표준편차를 소수 첫째 자리까지 반올림해 한 줄씩 출력하세요.
# 5. 각 결과에 값이 두 개씩 나오는 이유를 설명하세요.
#
# 예상 결과
# [3315.    43.8]
# [1942.7   60. ]

# data = np.array(
#     [
#         [4603, 2],
#         [4967, 21],
#         [3632, 147],
#         [58, 5],
#     ]
# )

# # 이 아래에 풀이를 작성하세요.

# # print(np.round(data.mean(axis=0), 1))
# # print(np.round(data.std(axis=0), 1))


# # 10_02 실습 7. 파일에서 회전수를 불러와 통계 내기
# #
# # 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수 열만 불러오세요.
# # 2. 전체 회전수의 평균을 구하세요.
# # 3. 표준편차를 구하세요. NumPy 기본값(ddof=0)을 사용하세요.
# # 4. 최솟값과 최댓값을 구하세요.
# # 5. 평균, 표준편차, 최솟값과 최댓값을 아래처럼 출력하세요.
# #    다른 값에 비해 최솟값이 유난히 작은 이유를 생각해 보세요.
# #
# # 예상 결과
# # 4212.6
# # 1144.9
# # 58.0 4987.0

# file_path = "data/10_mct_tool.csv"

# # 이 아래에 풀이를 작성하세요.

# rpm = np.loadtxt(file_path, delimiter=",", skiprows=1, usecols=4, encoding="utf-8")

# avg = np.round(rpm.mean(), 1)
# standard = np.round(rpm.std(), 1)
# minimum = rpm.min()
# maximum = rpm.max()


# # print(f"""예상 결과
# # {avg}
# # {standard}
# # {minimum} {maximum}""")


# # 10_02 실습 8. 걸러낸 값들만 모아 통계 내기
# #
# # 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 토크 열만 불러오세요.
# # 2. 토크가 10을 초과하는 값만 골라내세요.
# # 3. 선택한 값을 원래 순서대로 출력하세요.
# # 4. 선택한 값의 개수와 평균을 한 줄에 출력하세요.
# # 5. 전체 토크의 평균도 출력하고 선택한 값의 평균과 얼마나 차이 나는지 확인하세요.
# #
# # 예상 결과
# # [ 21. 147. 146.  21.]
# # 4 83.8
# # 10.7
# #
# # 평균 차이는 반올림 전의 값으로 비교하고, 평균은 출력할 때 소수 첫째 자리까지 표시하세요.

# file_path = "data/10_mct_tool.csv"

# # 이 아래에 풀이를 작성하세요.

# torq = np.loadtxt(
#     file_path,
#     delimiter=",",
#     skiprows=1,
#     usecols=5,
#     encoding="utf-8",
# )


# over = torq[torq > 10]
# count_over = len(over)

# avg = over.mean()
# print(f"""{over}
# {avg:.1f}
# {count_over}
# """)


# # 10_02 실습 9. 불러오기부터 통계까지 한 흐름으로
# #
# # 1. file_path가 가리키는 CSV에서 첫 줄의 열 이름을 건너뛰고 회전수와 토크 두 열을 함께 불러오세요.
# # 2. 불러온 배열의 형태와 자료형을 한 줄에 출력하세요.
# # 3. 회전수 열만 따로 꺼내세요.
# # 4. 회전수가 2000 미만인 시점의 회전수만 골라내세요.
# # 5. 선택한 시점의 개수와 평균 회전수를 한 줄에 출력하고, 다음 줄에 전체 평균을 출력하세요.
# #    두 평균은 소수 첫째 자리까지 표시하세요.
# #
# # 예상 결과
# # (40, 2) float64
# # 4 933.0
# # 4212.6

# file_path = "data/10_mct_tool.csv"

# # 이 아래에 풀이를 작성하세요.
# rpm_torq = np.loadtxt(
#     file_path,
#     delimiter=",",
#     skiprows=1,
#     usecols=(4, 5),
#     encoding="utf-8",
# )


# print(rpm_torq.shape, rpm_torq.dtype)

# rpm = rpm_torq[:, 0]
# avg = rpm.mean()
# rpm_low = rpm[rpm < 2000]
# count_low = len(rpm_low)
# avg_low = rpm_low.mean()

# print(f"""{count_low} {avg_low:.1f}
# {avg:.1f}""")


def read_data(path):
    return np.loadtxt(path, delimiter=",", skiprows=1, encoding="utf-8", dtype=str)


def get_col_stats(data, col_idx):
    selected_col = data[:, col_idx].astype(int)
    avg = selected_col.mean()
    median = np.median(selected_col)
    std = selected_col.std()
    return avg, median, std


def check_low_rpm(data):

    rpm = data[:, 3].astype(int)
    low_rpm = rpm[rpm < 2000]
    low_rpm_time = data[:, 0][rpm < 2000]
    return low_rpm, low_rpm_time


def print_data_summary(data, name):
    avg, median, std = get_col_stats(data, 3)
    low_time, low_rpm = check_low_rpm(data)

    print(f"""{name}
    평균: {avg}, 중앙값: {median}, 표준편차: {std}
    저속 경과초: {low_time}
    저속 회전수: {low_rpm}""")


mct_a = read_data("data/10_mct_A.csv")
mct_b = read_data("data/10_mct_B.csv")

print_data_summary(mct_a, "mct_a")
print_data_summary(mct_b, "mct_b")
