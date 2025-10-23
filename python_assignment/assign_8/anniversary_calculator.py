# [계획 1] 모듈 임포트: 날짜/시간 처리를 위한 datetime 모듈 임포트
import datetime
import sys

# [계획 2] 현재 시간 함수 정의
def get_current():
	"""현재 날짜와 시간을 datetime 객체로 반환합니다."""
	# [계획 2] 현재 시간 가져오기
	return datetime.datetime.now()

# [계획 3] 날짜 계산 함수 정의
def get_after_date(now, day):
	"""
	주어진 날짜(now)로부터 day일 후의 날짜를 계산하여 반환합니다.
	Args:
		now (datetime.datetime): 기준 날짜
		day (int): 더할 일수 (N)
	Returns:
		datetime.datetime: N일 후의 날짜
	"""
	# [계획 3] timedelta를 사용하여 날짜 계산
	future_date = now + datetime.timedelta(days=day)
	return future_date

# [계획 4] 결과 기록 함수 정의
def log_result(now_str, input_day, result_str, filepath="d_day.txt"):
	"""
	계산 결과를 지정된 파일에 Append 모드로 기록합니다.
	기록 형식: 현재날짜/입력값/결과메시지
	"""
	try:
		# [계획 4] 파일 Append 모드(a)로 열기
		with open(filepath, 'a', encoding='utf-8') as f:
			# 요구사항에 맞는 기록 형식: 날짜/입력값/결과
			log_entry = f"{now_str}/{input_day}/{result_str}\n"
			f.write(log_entry)
		print(f"\n[알림] 계산 결과가 '{filepath}' 파일에 성공적으로 기록되었습니다.")
	except IOError as e:
		# 파일 기록 오류 발생 시 메시지 출력
		print(f"\n[오류] 파일 기록 중 오류가 발생했습니다: {e}", file=sys.stderr)

# [계획 5] 메인 로직 정의
def main():
	# [계획 5] 기본값 설정
	DEFAULT_DAY = 100

	# [계획 5 & 입력 처리] N일 입력 처리 루프
	while True:
		# 사용자에게 N일 입력 요청 (기본값 안내)
		user_input = input(f"계산할 일수(N)를 입력하세요 (기본값: {DEFAULT_DAY}일): ").strip()

		# 입력이 없으면 기본값 사용
		if not user_input:
			N = DEFAULT_DAY
			print(f"-> 입력이 없어 기본값 {N}일로 설정합니다.")
			break

		# 숫자인지 확인하고 N 설정
		try:
			N = int(user_input)
			if N <= 0:
				print("[경고] 일수는 0보다 커야 합니다. 다시 입력해주세요.")
				continue
			break # 유효한 입력이면 루프 종료
		except ValueError:
			print("[경고] 유효한 숫자를 입력해야 합니다. 다시 입력해주세요.")

	# [계획 5] 계산 실행

	# 현재 날짜 및 시간 가져오기
	now = get_current()
	# N일 후 날짜 계산
	future_date = get_after_date(now, N)

	# 출력 및 기록을 위한 문자열 포맷 설정 (예시 출력 형식과 동일하게 맞춤)
	NOW_FORMAT = "%Y-%m-%d %H:%M:%S"

	now_str = now.strftime(NOW_FORMAT)
	future_date_str = future_date.strftime(NOW_FORMAT)

	# [예시 출력]에 맞는 최종 결과 메시지 형식
	output_message = f"{future_date_str} (기념일 D+{N})"

	# [계획 5] 결과 출력
	print("=" * 50)
	print(f"오늘: {now_str}")
	print(f"{N}일 후: {output_message}")
	print("=" * 50)

	# [계획 5] 기록 (log_result 함수 호출)
	# 기록할 결과 문자열 (결과 부분)
	result_for_log = f"{future_date_str} (기념일 D+{N})"
	log_result(now_str, N, result_for_log)

if __name__ == "__main__":
	main()
