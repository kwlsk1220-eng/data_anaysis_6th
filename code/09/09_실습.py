# 09_01 실습 1. 트레이스백으로 오류 원인 찾기
#
# 세 프로그램이 모두 중간에 멈춥니다. 각 파일을 따로 실행해 원인을 찾으세요.
#
# 1. 아래 세 코드 블록을 각각 temp.py, mean.py, sensor.py에 저장하세요.
#    줄 번호가 바뀌지 않도록 각 파일의 첫 줄부터 코드 세 줄만 붙여 넣으세요.
# 2. 파일을 하나씩 실행해 트레이스백에서 예외 이름과 발생 줄 번호를 찾으세요.
# 3. 오류가 발생한 줄의 코드를 확인하고 원인을 한 문장으로 설명하세요.
#
# 기록 양식
# 파일명    | 예외 이름 | 발생 줄 번호 | 원인
# temp.py   |          |              |
# mean.py   |          |              |
# sensor.py |          |              |

# text = "스물"
# temp = int(text)
# print(temp)

# total = 100
# count = 0
# print(total / count)

# print(sensor_id)
# sensor_id = "A2"
# print(sensor_id)

# 09_01 실습 2. 온도 입력 오류 처리하기
#
# 온도 기록기는 정수만 받습니다. 입력에 실패해도 마지막 안내가 나오게 하세요.
#
# 1. 실행할 때마다 "온도: "를 표시하고 값을 한 번만 입력받으세요.
# 2. 입력한 문자열을 int로 변환하고, 성공하면 "온도는" 뒤에 정수를 출력하세요.
# 3. 변환에 실패하면 try-except로 처리하고 "정수를 입력하세요"를 출력하세요.
# 4. 어느 경우든 마지막 줄에 "프로그램 계속"을 한 번만 출력하세요.
# 5. 25, 23.5, 덥다를 각각 입력해 결과를 확인하세요.
#
# 실행 예시 3회
# 온도: 25
# 온도는 25
# 프로그램 계속
#
# 온도: 23.5
# 정수를 입력하세요
# 프로그램 계속
#
# 온도: 덥다
# 정수를 입력하세요
# 프로그램 계속
# try:
#     temp = int(input("온도: "))
#     print(f"온도는 {temp}")
# except:
#     print("정수를 입력하세요")

# print("프로그램 계속")


# 09_01 실습 3. 측정값에 따라 다른 안내 출력하기
#
# 100을 측정값으로 나눌 때 발생하는 두 예외를 각각 처리하세요.
#
# 1. "측정값: "을 표시하고 값을 한 번 입력받으세요. 소수도 허용합니다.
# 2. 0이 아닌 수를 입력하면 100을 그 수로 나눈 결과를 출력하세요.
# 3. 숫자로 바꿀 수 없는 경우와 0으로 나누는 경우에 서로 다른 안내를 출력하세요.
# 4. 성공 여부와 관계없이 마지막 줄에 "계산 종료"를 한 번만 출력하세요.
# 5. 2.5, 결측, 0을 각각 입력해 결과와 마지막 줄을 확인하세요.
#
# 실행 예시 3회
# 측정값: 2.5
# 40.0
# 계산 종료
#
# 측정값: 결측
# 숫자가 아닙니다
# 계산 종료
#
# 측정값: 0
# 0으로 나눌 수 없습니다
# 계산 종료

# try:
#     value = float(input("측정값: "))
#     print(100 / value)
# except ZeroDivisionError:
#     print("0으로 나눌 수 없습니다")

# except ValueError:
#     print("숫자가 아닙니다")

# print("계산 종료")

# 09_02 실습 1. 오류가 나도 파일이 닫힐까?
#
# 검사 파일의 첫 줄을 읽다가 오류가 나면 파일이 닫히는지 확인합니다.
# 이 실습은 별도 파일에서 실행하세요.
#
# 1. data/09_ict_inspection.csv를 UTF-8로 열고 파일 객체를 f에 저장하세요.
# 2. 정수 하나를 입력받아 첫 줄에서 해당 인덱스의 글자를 출력하세요.
# 3. finally에서 파일을 닫고 f.closed를 출력해 닫혔는지 확인하세요.
# 4. 인덱스 0과 999를 각각 입력해 두 번 실행하세요.
# 5. IndexError는 처리하지 말고, 두 실행에서 파일이 닫혔는지 비교하세요.
#
# 확인할 결과
# 0을 입력하면 첫 글자 "검"과 "파일 닫힘: True"가 나옵니다.
# 999를 입력하면 "파일 닫힘: True"와 IndexError가 모두 보입니다.

# try:
#     f = open("data/09_ict_inspection.csv", encoding="utf-8")
#     num = int(input("정수를 입력하세요: "))
#     first_line = f.readline()
#     print(first_line[num])
# finally:
#     f.close()
#     print(f"파일 닫힘: {f.closed}")


# 09_02 실습 2. 검사 파일의 측정값 합계 구하기
#
# 파일이 없거나 일부 측정값을 읽을 수 없는 날에도 합계를 표시합니다.
#
# 1. 파일명만 입력받아 data 폴더에서 해당 CSV를 읽으세요.
# 2. 첫 줄은 헤더입니다. 둘째 줄부터 세 번째 칸인 측정값을 합산하세요.
# 3. 측정값 칸이 없거나 실수로 바꿀 수 없으면 그 행만 빼세요. 음수는 포함하세요.
# 4. 파일이 없으면 "파일 없음"을 출력하고 합계는 0.00으로 표시하세요.
# 5. 아래 두 파일명으로 각각 실행하고 합계를 소수 둘째 자리까지 출력하세요.
#
# 실행 예시 2회
# 파일명: 09_ict_inspection_dirty.csv
# 합계: 27594.74
#
# 파일명: 09_없는파일.csv
# 파일 없음
# 합계: 0.00

# import os
# import csv

# filename = input("파일명: ")
# path = os.path.join("data", filename)

# value_sum = 0
# error = []
# try:
#     with open(path, "r", encoding="utf-8") as f:
#         lines = list(csv.reader(f))[1:]
# except FileNotFoundError:
#     value_sum = 0.00
#     print("파일 없음")

# lines=[]
# for line in lines:
#     try:
#         value_sum += float(line[2])
#     except (IndexError,ValueError):
#         error.append(line)
#         continue


# print(f"합계: {value_sum:.f}")

# 실습 3. 합계에서 빠진 검사 기록 확인하기

# 상황 검사 기록 21건 중 몇 건이 합계에 들어갔고 나머지는 왜 빠졌는지 보고합니다.

# 실습 2의 파일 읽기 부분을 그대로 두고 09_ict_inspection_dirty.csv를 사용하세요.

# 숫자로 바꿀 수 있는 측정값은 음수도 합산하고, 실습 5를 위해 목록에 담으세요.

# 제외 사유를 빈칸, 문자, 측정값 칸 자체가 없는 경우로 구분해 건수를 세세요.

# 전체, 집계, 제외 건수와 합계(소수 둘째 자리), 사유별 제외 건수를 출력하세요.

# 검사ID 9003의 -999는 합계에 들어갈까요? 그 이유를 설명하세요.
# 실행 결과전체 21건, 집계 17건, 제외 4건, 합계 27594.74
# {'빈칸': 3, '문자': 1, '칸 없음': 0}


import os
import csv

filename = input("파일명: ")
path = os.path.join("data", filename)

value_sum = 0
error = []
lines = []
try:
    with open(path, "r", encoding="utf-8") as f:
        lines = list(csv.reader(f))[1:]
except FileNotFoundError:
    value_sum = 0.00
    print("파일 없음")

exclude_counts = {"빈칸": 0, "문자": 0, "칸 없음": 0}
valid_values = []


for line in lines:
    if len(line) < 3:
        exclude_counts["칸 없음"] += 1
    elif line[2] == "":
        exclude_counts["빈칸"] += 1
        continue
    try:
        val = float(line[2])
        value_sum += val
        valid_values.append(val)
    except ValueError:
        exclude_counts["문자"] += 1


total_count = len(lines)
valid_count = len(valid_values)
exclude_count = sum(exclude_counts.values())

print(
    f"전체 {total_count}건, 집계 {valid_count}건, 제외 {exclude_count}건, 합계 {value_sum:.2f}"
)
print(exclude_counts)


# 실습 4. 검사 파일 하나가 빠져도 계속 읽기
#
# 상황: 검사 파일 세 개 중 두 번째 파일이 빠져도 마지막 파일까지 읽어야 합니다.
# 1. data 폴더에서 아래 파일 세 개를 순서대로 끝까지 읽으세요.
# 2. 첫 파일은 09_ict_inspection.csv, 두 번째는 09_없는파일.csv입니다.
# 3. 세 번째는 09_ict_inspection_dirty.csv입니다. 없는 파일은 만들지 마세요.
# 4. 파일이 없으면 해당 파일명을 알리고 다음 파일을 계속 읽으세요.
# 5. 끝까지 읽은 파일 수를 출력하고 세 번째 파일까지 처리했는지 확인하세요.
#
# 실행 결과
# 파일 없음: 09_없는파일.csv
# 읽은 파일: 2개
# import os

# files = ["09_ict_inspection.csv", "09_없는파일.csv", "09_ict_inspection_dirty.csv"]


# count_read = 0


# for file in files:
#     path = os.path.join("data", file)
#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             content = f.read()
#
#     except FileNotFoundError:
#         print(f"파일 없음: {file}")
#     count_read += 1
# print(f"읽은 파일: {count_read}개")


# 실습 5. 측정 실패 표시가 평균에 미치는 영향
# 상황: 측정 실패를 뜻하는 -999가 평균을 얼마나 바꾸는지 확인합니다.

# 01. 값과 하한, 상한을 받아 범위 안의 값은 실수로 반환하는 함수를 만드세요.
# 02. 변환 실패와 범위 위반은 ValueError로 알리세요. 범위 위반에는 raise를 쓰세요.


# 03. 하한 0, 상한 5000으로 '0', '5000', '결측', '-999', '5001'의 통과 여부를 출력하세요.


# 04. 0 이상 5000 이하를 기준으로 실습 3의 측정값을 검증해 실패한 값만 빼세요.


# 05. 검증 전후의 건수와 평균을 출력하세요. 평균은 소수 둘째 자리까지 표시하세요.


# [마지막 두 줄 출력 예시]
# 검증 전 17건, 평균 1623.22
# 검증 후 16건, 평균 1787.11

list = ["0", "5000", "결측", "-999", "5001"]


def get_float(value, max, min):
    float_value = float(value)
    if not (min <= float_value <= max):
        raise ValueError("범위 위반")

    return float_value


min_val = float(input("하한: "))
max_val = float(input("상한: "))

for i in list:
    try:
        print(f"통과: {get_float(i,max_val,min_val)}")
    except ValueError:
        print(f"실패: {i}")


float_list = []
count_fail = 0
for value in valid_values:
    try:
        float_value = get_float(value, max_val, min_val)
    except ValueError as e:
        continue
    float_list.append(float_value)

before_avg = sum(valid_values) / len(valid_values)
after_avg = sum(float_list) / len(float_list)

print(e)
print(f"검증 전 {len(valid_values)}건, 평균 {before_avg:.2f}")
print(f"검증 후 {len(float_list)}건, 평균 {after_avg:.2f}")

# avg_int_list=
# print(검증 전 {}건, 평균 {})


# 아놔 이상한거 풀었네
# 실습 5. 유효한 측정값으로 리포트 작성하기
#
# 상황: 검사 담당자에게 전달할 최종 통계와 제외 건수를 한 파일에 정리하세요.
# 1. 실습 4의 유효 행으로 측정값의 평균, 최댓값, 최솟값을 다시 계산하세요.
# 2. 전체, 유효, 제외 건수를 먼저 적으세요. 평균은 소수 둘째 자리까지 표시하세요.
# 3. 오른쪽 견본에 맞춰 작업 폴더에 09_report.txt로 저장하세요. 유효 행이 없으면 저장하지 마세요.
# 4. 저장한 파일을 열어 실습 3과 비교하세요. 평균과 최솟값이 어떻게 달라졌나요?
#
# 09_report.txt 파일 견본
# === ICT 검사 분석 리포트 ===
# 전체 21행, 유효 16건, 제외 5건
# 측정값 통계
# 평균 1787.11
# 최대 4366.23
# 최소 0.0

# import os
# import csv

# files = "09_ict_inspection.csv"


# count_except = 0
# valid_val_sum = 0
# count_read = 0
# valid_val = []
# path = os.path.join("data", file)
# with open(path, "r", encoding="utf-8", newline="") as f:
#     contents = list(csv.reader(f))


# for content in contents:
#     count_read += 1
#     if len(content) < 3:
#         count_except = +1
#     elif content[2] == "":
#         count_except = +1
#     try:
#         val = float(content[2])
#         valid_val_sum += val
#         valid_val.append(val)
#     except:
#         count_except = +1
# try:
#     avg_val = valid_val_sum / len(valid_val)
#     max_val = max(valid_val)
#     min_val = min(valid_val)
# except ZeroDivisionError:
#     print("유효한 값이 없습니다.")

# report = (
#     "=== ICT 검사 분석 리포트 ===\n"
#     f"전체 {count_read}행, 유효 {len(valid_val)}건, 제외 {count_except}건\n"
#     "측정값 통계\n"
#     f"평균 {avg_val:.2f}\n"
#     f"최대 {max_val}\n"
#     f"최소 {min_val}\n"
# )
# with open("09_report.txt", "w", encoding="utf-8") as f:
#     f.write(report)
