import re
from collections import Counter
from operator import itemgetter

def analyze_log_file(log_filepath="server.log", errors_filepath="errors.txt", report_filepath="report.txt"):
	"""
	서버 로그 파일을 분석하여 에러 라인을 추출하고, 키워드 빈도를 집계한 후 리포트를 생성합니다.

	Args:
		log_filepath (str): 입력 로그 파일 경로 (기본값: server.log)
		errors_filepath (str): 에러 라인 저장 파일 경로 (기본값: errors.txt)
		report_filepath (str): 최종 리포트 저장 파일 경로 (기본값: report.txt)
	"""

	# --- Step 1: 데이터 초기화 ---
	# 구현 내용: 분석을 위한 변수 준비
	total_lines = 0
	error_lines = []

	# 분석할 에러 키워드 목록을 정의합니다. 대소문자를 구분하지 않고 검색할 것입니다.
	# 각 키워드는 리포트에서 사용될 이름과 실제 로그에서 찾을 패턴으로 구성됩니다.
	ERROR_KEYWORDS = {
		'Timeout': ['Timeout', 'timed out', 'delay'],
		'DB Connection': ['DB Connection', 'Database lock', 'transaction rollback'],
		'Auth Failure': ['Authentication Failed', 'Invalid token', 'Account disabled', 'session key']
	}

	# 키워드 빈도를 저장할 딕셔너리를 Counter로 초기화합니다.
	keyword_counts = Counter()

	# --- Step 2: 로그 파일 처리 ---
	# 구현 내용: server.log 파일을 읽고 ERROR 라인 및 키워드 빈도를 집계
	try:
		with open(log_filepath, 'r', encoding='utf-8') as f:
			for line in f:
				total_lines += 1 # 1) total_lines 증가

				# 2) 라인에 "ERROR" 문자열이 포함되어 있는지 확인 (대소문자 무시)
				if 'ERROR' in line.upper():
					error_lines.append(line.strip()) # 3) 에러 라인일 경우, error_lines에 추가

					# 4) 에러 키워드 빈도 집계
					for keyword_name, patterns in ERROR_KEYWORDS.items():
						for pattern in patterns:
							# 라인에 키워드 패턴이 포함되어 있으면 카운트 (하나의 에러 라인에 대해 키워드는 한 번만 카운트)
							if re.search(re.escape(pattern), line, re.IGNORECASE):
								keyword_counts[keyword_name] += 1
								break # 해당 키워드에 대한 카운트를 했으면 다음 키워드로 넘어감

	except FileNotFoundError:
		print(f"오류: 입력 파일 '{log_filepath}'을(를) 찾을 수 없습니다. 파일을 확인해주세요.")
		return # 파일이 없으면 분석 중단

	error_line_count = len(error_lines)

	# --- Step 3: errors.txt 생성 ---
	# 구현 내용: 에러 라인만 별도 파일(errors.txt)에 저장
	try:
		with open(errors_filepath, 'w', encoding='utf-8') as f:
			f.write('\n'.join(error_lines) + '\n')
		print(f"상세 에러 라인 {error_line_count}건을 '{errors_filepath}'에 저장했습니다.")
	except IOError as e:
		print(f"오류: '{errors_filepath}' 파일에 쓰는 중 문제가 발생했습니다: {e}")
		return

	# --- Step 4: 리포트 데이터 정리 ---
	# 구현 내용: 키워드 빈도수 기준 상위 3개 키워드 추출

	# 빈도수가 0이 아닌 키워드만 필터링하고 상위 3개를 추출합니다.
	sorted_keywords = keyword_counts.most_common(3)

	# Top 키워드 요약 문자열을 생성합니다. (예: Timeout(49), DB(45), Auth(26))
	top_keywords_summary = []
	for name, count in sorted_keywords:
		top_keywords_summary.append(f"{name}({count})")

	top_keywords_string = ", ".join(top_keywords_summary)

	# --- Step 5: report.txt 및 콘솔 출력 ---
	# 구현 내용: 리포트 내용을 파일에 작성하고 콘솔에 출력

	report_content = [
		f"--- 로그 파일 에러 통계 리포트 ({log_filepath}) ---",
		f"분석 일자: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
		"---------------------------------------------------",
		f"총 라인 수: {total_lines:,} 라인",
		f"ERROR 라인 수: {error_line_count:,} 건",
		"",
		f"[Top {len(sorted_keywords)} 에러 키워드] {top_keywords_string}",
		"---------------------------------------------------",
		f"상세 리포트: {report_filepath}",
		f"에러 라인 목록: {errors_filepath}",
	]
	report_text = "\n".join(report_content)

	try:
		# report.txt 파일에 리포트 작성
		with open(report_filepath, 'w', encoding='utf-8') as f:
			f.write(report_text)

		# 콘솔 출력 (요구사항 예시 출력 형식에 맞춤)
		print("\n--- 분석 결과 요약 ---")
		print(f"총 {total_lines:,}라인 중 ERROR {error_line_count:,}건")
		print(f"[Top{len(sorted_keywords)}] {top_keywords_string}")
		print(f"상세 리포트: {report_filepath} / {errors_filepath}")
		print("----------------------")

	except IOError as e:
		print(f"오류: '{report_filepath}' 파일에 쓰는 중 문제가 발생했습니다: {e}")


# 현재 시간을 가져오기 위해 datetime 모듈을 추가로 import 합니다.
from datetime import datetime

if __name__ == "__main__":
	analyze_log_file()
