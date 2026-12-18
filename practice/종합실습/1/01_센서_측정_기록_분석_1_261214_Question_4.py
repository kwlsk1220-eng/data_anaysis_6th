# ? 종합 실습  |  문제 1. 센서 측정 기록 분석

# * 센서는 작동을 시작한 지 15초가 지나면 처음으로 데이터를 측정합니다.
# * 이후에도 15초마다 한 번씩 측정합니다.
# * 사용자에게 총 작동 시간을 '분:초' 형식으로 입력받아 아래와 같이 출력하세요.
# * 입력은 항상 올바른 형식으로 주어집니다. 측정 시각과 입력한 시각이 정확히
# * 일치하면 해당 측정은 이미 끝난 것으로 봅니다.

"""
[실행 예시 1]
작동 시간을 입력하세요: 02:17

총 작동 시간: 137초
총 측정 횟수: 9회
다음 측정까지 남은 시간: 13초

[실행 예시 2]
작동 시간을 입력하세요: 02:30

총 작동 시간: 150초
총 측정 횟수: 10회
다음 측정까지 남은 시간: 15초

[실행 예시 3]
작동 시간을 입력하세요: 00:07

총 작동 시간: 7초
총 측정 횟수: 0회
다음 측정까지 남은 시간: 8초
"""

# 아래에 풀이를 작성하고 실행 예시의 세 가지 입력값으로 각각 실행해 보세요.

print("[실행 예시 1]")
op_time = input("작동 시간을 입력하세요:")
spl_op_time = op_time.split(":")  # 02, 17
# print(spl_op_time)
op_time_sec = int(spl_op_time[0]) * 60 + int(spl_op_time[1])  # 02*60+17
print(f"""총 작동 시간: {op_time_sec}초
총 측정 횟수: {op_time_sec//15}회
다음 측정까지 남은 시간: {15-op_time_sec%15}초""")  # 15-나머지


print("[실행 예시 2]")
op_time = input("작동 시간을 입력하세요:")
spl_op_time = op_time.split(":")
# print(spl_op_time)
op_time_sec = int(spl_op_time[0]) * 60 + int(spl_op_time[1])
print(f"""총 작동 시간: {op_time_sec}초
총 측정 횟수: {op_time_sec//15}회
다음 측정까지 남은 시간: {15-op_time_sec%15}초""")

print("[실행 예시 3]")
op_time = input("작동 시간을 입력하세요:")
spl_op_time = op_time.split(":")
# print(spl_op_time)
op_time_sec = int(spl_op_time[0]) * 60 + int(spl_op_time[1])
print(f"""총 작동 시간: {op_time_sec}초
총 측정 횟수: {op_time_sec//15}회
다음 측정까지 남은 시간: {15-op_time_sec%15}초""")
