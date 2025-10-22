import random
import os

# --- 1. 상수 및 초기 설정 ---
NUM_ROUNDS = 10000
RPS = ["가위", "바위", "보"]

# 결과 카운터 초기화
a_wins = 0
b_wins = 0
draws = 0

# A, B 플레이어가 낸 손 모양의 총 빈도 카운터 (총 20,000회)
rps_counts = {"가위": 0, "바위": 0, "보": 0}

# 파일 저장 경로
FILE_NAME = "rps_summary.txt"

# --- 2. 승패 판정 로직 함수 정의 ---
def determine_winner(a_choice: str, b_choice: str) -> str:
    """
    두 플레이어의 손 모양을 비교하여 승패를 결정합니다.
    """
    if a_choice == b_choice:
        return "Draw"

    # A가 이기는 조건: (가위>보), (바위>가위), (보>바위)
    if (a_choice == "가위" and b_choice == "보") or \
       (a_choice == "바위" and b_choice == "가위") or \
       (a_choice == "보" and b_choice == "바위"):
        return "A_Win"
    else:
        return "B_Win"

# --- 3. 시뮬레이션 실행 (10,000회 반복) ---
for _ in range(NUM_ROUNDS):
    # 무작위 손 모양 선택
    a_choice = random.choice(RPS)
    b_choice = random.choice(RPS)

    # 승패 판정
    result = determine_winner(a_choice, b_choice)

    # 결과 집계
    if result == "A_Win":
        a_wins += 1
    elif result == "B_Win":
        b_wins += 1
    else:
        draws += 1

    # 손 모양 빈도 누적 (A와 B가 낸 모든 손 모양 카운트)
    rps_counts[a_choice] += 1
    rps_counts[b_choice] += 1

# --- 4. 최종 통계 계산 ---
TOTAL_THROWS = NUM_ROUNDS * 2 # 총 20,000회
MAX_COUNT = 0
MOST_FREQUENT_HAND = ""

# 가장 많이 나온 손 모양 찾기
for hand, count in rps_counts.items():
    if count > MAX_COUNT:
        MAX_COUNT = count
        MOST_FREQUENT_HAND = hand

# 가장 많이 나온 손의 비율 계산
most_frequent_percentage = (MAX_COUNT / TOTAL_THROWS) * 100

# 승패 비율 계산
a_win_rate = (a_wins / NUM_ROUNDS) * 100
b_win_rate = (b_wins / NUM_ROUNDS) * 100
draw_rate = (draws / NUM_ROUNDS) * 100


# --- 5. 결과 출력 및 저장 ---

# 5-1. 콘솔 출력
print("\n--- 가위바위보 1만 회 시뮬레이션 결과 요약 ---")
print(f"A 승 {a_wins} / B 승 {b_wins} / 무 {draws}")
print(f"가장 많이 나온 손: {MOST_FREQUENT_HAND} ({most_frequent_percentage:.1f}%)")
print(f"결과 저장: {FILE_NAME}\n")


# 5-2. 파일 저장 (rps_summary.txt)
file_content = f"""
=====================================================
가위바위보 1만 회 시뮬레이션 최종 보고서
=====================================================

1. 게임 개요
총 라운드 수: {NUM_ROUNDS}회
총 손 모양 던지기 횟수 (A+B): {TOTAL_THROWS}회

2. 최종 승패 집계 (횟수 및 비율)
-----------------------------------------------------
컴퓨터 A 승리 횟수: {a_wins}회 ({a_win_rate:.2f}%)
컴퓨터 B 승리 횟수: {b_wins}회 ({b_win_rate:.2f}%)
무승부 횟수: {draws}회 ({draw_rate:.2f}%)
-----------------------------------------------------

3. 손 모양 빈도 분석
-----------------------------------------------------
가위 총 횟수: {rps_counts['가위']}회
바위 총 횟수: {rps_counts['바위']}회
보 총 횟수: {rps_counts['보']}회

가장 많이 나온 손: {MOST_FREQUENT_HAND}
가장 많이 나온 손의 비율: {most_frequent_percentage:.1f}% (총 {TOTAL_THROWS}회 중 {MAX_COUNT}회)
-----------------------------------------------------
"""

try:
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        f.write(file_content)
except Exception as e:
    print(f"파일 저장 중 오류 발생: {e}")

# 5-3. (선택적) 실행 확인 메시지
if os.path.exists(FILE_NAME):
    print(f"'{FILE_NAME}' 파일에 상세 결과가 성공적으로 저장되었습니다.")
