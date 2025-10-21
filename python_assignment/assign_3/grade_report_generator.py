import csv
import os

# 파일 경로 정의
INPUT_FILE = 'scores.csv'
OUTPUT_FILE = 'grade_report.csv'
SUBJECTS = ['kor', 'eng', 'math']

def get_grade(average):
	"""평균 점수에 따라 학점을 반환합니다."""
	if average >= 90:
		return 'A'
	elif average >= 80:
		return 'B'
	elif average >= 70:
		return 'C'
	elif average >= 60:
		return 'D'
	else:
		return 'F'

def calculate_student_results(student_data):
	"""
	학생별 평균 점수와 학점을 계산하고, 결과를 리스트로 반환합니다.
	또한, 콘솔에 학생별 결과를 출력합니다.
	"""
	processed_results = []

	print("\n--- 학생별 학점 배정 결과 ---")

	for row in student_data:
		try:
			# 점수 추출 및 정수형 변환
			name = row['name']
			scores = [int(row[subj]) for subj in SUBJECTS]

			# 평균 계산 및 반올림 (소수점 첫째 자리까지)
			average = sum(scores) / len(scores)
			rounded_average = round(average, 1)

			# 학점 배정
			grade = get_grade(rounded_average)

			# 결과 출력
			print(f"{name}: 평균 {rounded_average:.1f} → {grade}")

			# 저장할 데이터 구조에 추가
			processed_results.append({
				'name': name,
				'average': rounded_average,
				'grade': grade
			})

		except ValueError as e:
			# 점수가 숫자가 아닌 경우 오류 처리
			print(f"[경고] {row.get('name', '이름 없음')} 학생의 점수 데이터에 오류가 있습니다: {e}. 해당 데이터는 건너뜁니다.")
		except Exception as e:
			print(f"[오류] 처리 중 예기치 않은 오류 발생: {e}")

	print("---------------------------------")
	return processed_results

def calculate_subject_stats(student_data):
	"""과목별 평균, 최고점, 최저점을 계산하고 콘솔에 출력합니다."""
	print("\n--- 과목별 성적 요약 ---")

	if not student_data:
		print("[요약] 처리할 학생 데이터가 없습니다.")
		return

	num_students = len(student_data)

	for subject in SUBJECTS:
		subject_scores = []

		# 유효한 점수만 추출
		for row in student_data:
			try:
				score = int(row[subject])
				subject_scores.append(score)
			except (ValueError, KeyError):
				# 유효하지 않은 데이터는 통계 계산에서 제외
				continue

		if not subject_scores:
			print(f"[요약] {subject.upper()} 과목: 유효한 점수 데이터가 부족합니다.")
			continue

		# 통계 계산
		total_score = sum(subject_scores)
		avg_score = total_score / len(subject_scores)
		max_score = max(subject_scores)
		min_score = min(subject_scores)

		# 결과 출력 (예시 출력 형식에 맞춤)
		# 국어, 영어, 수학으로 출력하기 위해 딕셔너리 사용
		subject_names = {'kor': '국어', 'eng': '영어', 'math': '수학'}

		print(f"[요약] {subject_names.get(subject)} 평균 {avg_score:.1f} / 최고 {max_score} / 최저 {min_score}")

	print("----------------------------")

def save_report(results):
	"""계산된 학생별 결과를 grade_report.csv 파일로 저장합니다."""
	fieldnames = ['name', 'average', 'grade']

	try:
		with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as csvfile:
			writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

			writer.writeheader()
			writer.writerows(results)

		print(f"\n[성공] 학점 배정 리포트가 '{OUTPUT_FILE}' 파일로 성공적으로 저장되었습니다.")
		print(f"저장된 항목 수: {len(results)}")

	except IOError as e:
		print(f"\n[오류] 출력 파일 '{OUTPUT_FILE}'을 쓰는 도중 오류 발생: {e}")

def main():
	"""메인 프로그램 실행 함수입니다."""

	# 1. 입력 파일이 존재하는지 확인 (테스트용 CSV 파일 생성)
	if not os.path.exists(INPUT_FILE):
		print(f"'{INPUT_FILE}' 파일이 존재하지 않아 테스트용 파일을 생성합니다.")
		try:
			with open(INPUT_FILE, 'w', newline='', encoding='utf-8') as f:
				writer = csv.writer(f)
				writer.writerow(['name', 'kor', 'eng', 'math'])
				writer.writerow(['Kim', '82', '90', '78'])
				writer.writerow(['Lee', '95', '88', '92'])
				writer.writerow(['Park', '60', '75', '58'])
			print(f"테스트 데이터가 '{INPUT_FILE}'에 기록되었습니다.")
		except Exception as e:
			print(f"[오류] 테스트 파일 생성 실패: {e}")
			return

	# 2. 데이터 로드
	all_data = []
	try:
		with open(INPUT_FILE, 'r', newline='', encoding='utf-8') as csvfile:
			reader = csv.DictReader(csvfile)
			for row in reader:
				all_data.append(row)
	except FileNotFoundError:
		print(f"\n[치명적 오류] 입력 파일 '{INPUT_FILE}'을 찾을 수 없습니다. 경로를 확인해주세요.")
		return
	except Exception as e:
		print(f"\n[오류] 파일 읽기 중 예기치 않은 오류 발생: {e}")
		return

	if not all_data:
		print(f"\n[알림] '{INPUT_FILE}' 파일에 학생 데이터가 없습니다.")
		return

	# 3. 학생별 성적 처리 및 학점 배정
	student_results = calculate_student_results(all_data)

	# 4. 과목별 통계 산출 및 출력
	calculate_subject_stats(all_data)

	# 5. 결과 파일 저장
	if student_results:
		save_report(student_results)
	else:
		print("\n[알림] 처리된 유효한 학생 데이터가 없어 리포트를 저장하지 않습니다.")

if __name__ == '__main__':
	main()
