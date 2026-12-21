# 07_03 실습 1 · 기존 풀이를 함수로 바꾸기

# 06_02에서 완성한 두 파일을 복사하고 **복사본에서만** 작업하세요.
# 입력 데이터와 출력 형식은 유지합니다.
# 각 함수는 필요한 값을 매개변수로 받아 결과를 `return`하고, 출력은 함수 밖에서 합니다.

# [주어진 데이터의 예상 출력]
# 0.20 기준  점검 3대 / 발견 1대 / 놓친 설비 ['PRESS-11', 'PRESS-12']
# 0.15 기준  점검 5대 / 발견 2대 / 놓친 설비 ['PRESS-12']
# 추가 점검  이상 ['PRESS-11'] / 정상 ['PRESS-01']


readings = [
    ("PRESS-01", -0.1764),
    ("PRESS-02", 0.1000),
    ("PRESS-03", 0.0103),
    ("PRESS-04", -0.0126),
    ("PRESS-05", 0.2451),
    ("PRESS-06", 0.2131),
    ("PRESS-07", -0.0220),
    ("PRESS-08", -0.0366),
    ("PRESS-09", 0.0883),
    ("PRESS-10", -0.5406),
    ("PRESS-11", -0.1504),
    ("PRESS-12", -0.0071),
]
current_limit = 0.20
new_limit = 0.15

# 실제 이상 설비 ID입니다. 나머지 설비는 정상입니다.
faults = {"PRESS-10", "PRESS-11", "PRESS-12"}

# ── 06_02 풀이 ────────────────────────────────────────────
# 주어진 변수를 사용하세요. 각 목록 안에서 설비 ID의 순서는 자유입니다.


def check_abs_over(tuple_list, limit):
    """이름,값으로 이루어진 튜플리스트의 절댓값이 한계를 넘는지 확인하는 함수"""
    over_set = set()
    for i in tuple_list:
        if abs(i[1]) > limit:
            over_set.add(i[0])
    return over_set


over_set_cur = check_abs_over(readings, current_limit)
over_set_new = check_abs_over(readings, new_limit)


def get_inter_diff(set_1, set_2):
    """셋1, 2의 공통, 차이 요소 셋 튜플을 얻는 함수"""
    inter = set_1 & set_2
    diff = set_1 - set_2
    return inter, diff


match_miss_cur = get_inter_diff(over_set_cur, faults)  # 현재리밋 기준 이상 (발견, 놓침)
match_miss_new = get_inter_diff(over_set_new, faults)  # 새 리밋 기준 이상 (발견, 놓침)


over_set_add = over_set_new - over_set_cur  # 추가 점검 리스트
faults_ok_add = get_inter_diff(over_set_add, faults)  # 추가 점검 리스트 중 (이상, 정상)


def print_message(limit, over_set, match_miss):
    print(
        f"{limit} 기준 점검 {len(over_set)}대 / 발견 {len(match_miss[0])}대 / 놓친 설비 {match_miss[1]}"
    )


def print_message_add(faults_ok_add):
    print(f"추가 점검 이상 {faults_ok_add[0]} / 정상 {faults_ok_add[1]}")


print_message(current_limit, over_set_cur, match_miss_cur)
print_message(new_limit, over_set_new, match_miss_new)
print_message_add(faults_ok_add)
