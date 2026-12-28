# 실습 1. 검사 파일을 요약하는 함수 만들기
# 상황: 09_03의 함수를 이용해 검사 파일 한 개의 요약을 딕셔너리로 반환하세요.
#
# 요구사항:
# 01. 파일 경로, 열 인덱스, 하한, 상한을 받는 analyze 함수를 작성하세요.
# 02. 기본 설정은 측정값 열(인덱스 2)과 0 이상 5000 이하입니다. 첫 줄은 제목입니다.
# 03. 지정한 칸이 없거나 수로 바꿀 수 없거나 범위를 벗어나면 그 행을 제외하세요.
# 04. 전체 건수와 유효 건수를 담고, 유효값이 있을 때만 평균을 소수 둘째 자리까지 넣으세요.
# 05. 파일이 없으면 '파일 없음'과 경로를 출력하고 None을 반환하세요.
#
# 호출과 반환값 예시:
# analyze("data/09_ict_inspection_dirty.csv")
# -> {'total': 21, 'valid': 16, 'mean': 1787.11}


def stat_column(rows, column):
    column_value = []
    for i in rows:
        if column < 0 or column >= len(i):
            continue
        if not i[column].strip():
            continue
        try:
            float_val = float(i[column].strip())
        except ValueError:
            continue
        column_value.append(float_val)

    if not column_value:
        return [], None

    count_col = len(column_value)
    avg_col = round(sum(column_value) / count_col, 2)
    max_col = max(column_value)
    min_col = min(column_value)

    return column_value, {
        "count": count_col,
        "mean": avg_col,
        "max": max_col,
        "min": min_col,
    }


def get_header_row(list):
    if not list:
        return None, []
    header = list[0]
    row = list[1:]
    return header, row


import csv
import os


def analyze(path, column=2, min_val=0, max_val=5000):
    try:
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            header, rows = get_header_row(list(reader))
    except FileNotFoundError:
        print("파일 없음", path)
        return None
    if header is None or not rows:
        return {"total": 0, "valid": 0}

    column_value, stats = stat_column(rows, column)

    filtered = []
    for value in column_value:
        if not min_val <= value <= max_val:
            continue
        filtered.append(value)

    total = len(rows)
    valid = len(filtered)
    result = {
        "total": total,
        "valid": valid,
    }
    if valid > 0:  # 유효값이 있을 때만 평균을 계산해 넣음
        result["mean"] = round(sum(filtered) / valid, 2)

    return result


path = os.path.join("data", "09_ict_inspection_dirty.csv")

# print(analyze(path=path))


# 실습 2. 파일이 누락된 날의 분석 결과 확인하기
# 상황: 실습 1의 함수를 그대로 사용해 파일 하나가 빠져도 끝까지 분석하는지 확인하세요.
#
# 요구사항:
# 01. 실습 1의 마지막 호출을 바꿔 data 폴더에서 다음 세 파일을 차례로 분석하세요.
# 02. 09_ict_inspection.csv → 09_없는파일.csv → 09_ict_inspection_dirty.csv
# 03. 파일별로 경로와 결과를 출력하세요. 없는 파일은 안내만 한 번 표시하세요.
# 04. 실습용 파일은 9000 이상 9999 이하로 범위를 바꿔 한 번 더 분석하세요.
# 05. 유효값이 하나도 없는 경우와 파일이 없는 경우의 반환값을 비교하세요.
#
# 확인할 결과:
# 원본은 15건에 평균 1897.68, 누락 안내 후 실습용은 16건에 평균 1787.11
# 추가 호출의 반환값은 {'total': 21, 'valid': 0}입니다

# analyze("data/09_ict_inspection_dirty.csv")
# -> {'total': 21, 'valid': 16, 'mean': 1787.11}

file_paths = [
    os.path.join("data", "09_ict_inspection.csv"),
    os.path.join("data", "09_없는파일.csv"),
    os.path.join("data", "09_ict_inspection_dirty.csv"),
]

results = {}
for file_path in file_paths:

    result = analyze(path=file_path, min_val=9000, max_val=9999)
    results[file_path] = result

    print(f"경로: {file_path} | 결과: {result}")


# 실습 3. 측정값과 기준값의 유효 건수 비교하기
# 상황: 두 열의 유효 건수는 2건 차이입니다. 한쪽에만 포함되는 행도 2개일까요?
#
# 요구사항:
# 01. data/09_ict_inspection_dirty.csv의 측정값과 기준값을 각각 분석하세요.
# 02. 측정값은 세 번째 칸이며 0 이상 5000 이하인 값을 사용합니다.
# 03. 기준값은 네 번째 칸이며 0 이상 12000 이하인 값을 사용합니다.
# 04. analyze 함수 본문은 그대로 두고, 두 열의 분석 결과를 아래처럼 출력하세요.
# 05. 검사ID 9001~9004 중 한쪽 분석에만 포함되는 행을 찾아 이유를 설명하세요.
#
# 실행 결과:
# 측정값 {'total': 21, 'valid': 16, 'mean': 1787.11}
# 기준값 {'total': 21, 'valid': 18, 'mean': 3513.06}

measure = analyze(path=path, min_val=0, max_val=5000, column=2)
standard = analyze(path=path, min_val=0, max_val=12000, column=3)

print(f"""측정값{measure}
기준값{standard}""")


# 9001,9002,9003==> 기준값에만 포함(측정값 결측,빈값,음수)
# 9004==> 기준값 없음
