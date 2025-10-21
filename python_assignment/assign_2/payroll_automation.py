import csv
from datetime import datetime
import traceback
import os

start_time = datetime.now()
employees = []
high_salary_employees = []
processed_count = 0
high_salary_count = 0
error_message = "없음"

input_filename = 'employees.csv'
output_filename = 'high_salary.csv'
log_filename = 'payroll.log'

print(f"[{start_time.strftime('%Y-%m-%d %H:%M:%S')}] 급여 정산 프로세스 시작...")
print("-" * 40)

try:
	#1. employees.csv 파일 읽기
	#   └─ 헤더 행 건너뛰고 각 직원 데이터 파싱
	# 파일 열기
	if not os.path.exists(input_filename):
		raise FileNotFoundError(f"'{input_filename}' 파일이 존재하지 않습니다.")

	with open('employees.csv', 'r', encoding='utf-8') as file:
		# 첫 번째 줄(헤더) 읽고 건너뛰기
		header = file.readline()

		# 나머지 줄들 읽기
		for line in file:
			line = line.strip()

			# 빈 줄은 건너뛰기
			if not line:
				continue

			# 쉼표로 구분된 데이터 분리
			try:
				parts = line.split(',')
				if (len(parts) != 4):
					raise ValueError("데이터 컬럼 수가 올바르지 않습니다.")

				# 각 항목을 변수에 저장
				name = parts[0].strip()
				base_salary = int(parts[1].strip())
				bonus = int(parts[2].strip())
				tax_rate = float(parts[3].strip())
			except (ValueError, IndexError) as e:
				error_message = f"데이터 파싱 오류 발생 - 행: '{line}'. 오류: {e}"
				print(f"경고: {error_message} (이 행은 건너뜁니다)")
				continue

			#2. 각 직원의 total_salary 계산
			#   └─ 공식: base_salary + bonus - (base_salary + bonus) * tax_rate
			total_salary = int((base_salary + bonus) * (1 - tax_rate))

			# 직원 정보를 딕셔너리로 저장
			employee = {
				'name': name,
				'base_salary': base_salary,
				'bonus':bonus,
				'tax_rate': tax_rate,
				'total_salary': total_salary
			}

			employees.append(employee)
			processed_count += 1

	#3. 통계 계산 (모든 직원 기준)
	#   ├─ 평균 급여: 모든 base_salary의 평균
	#   ├─ 최고 급여: 최대 total_salary
	#   ├─ 최저 급여: 최소 total_salary
	#   └─ 세후 평균 급여: 모든 total_salary의 평균
	# 평균 급여
	if employee:
		avg_base_salary = sum(emp['base_salary'] for emp in employees) // len(employees)

		# 최고 급여
		max_total_salary = max(emp['total_salary'] for emp in employees)

		# 최저 급여
		min_total_salary = min(emp['total_salary'] for emp in employees)

		# 세후 평균 급여
		avg_net_salary = sum(emp['total_salary'] for emp in employees) // len(employees)
	else:
		avg_base_salary = 0
		max_total_salary = 0
		min_total_salary = 0
		avg_net_salary = 0

	#4. high_salary.csv 저장
	#   └─ total_salary >= 3,000,000인 직원만 필터링해서 저장
	high_salary_employees = [emp for emp in employees if emp['total_salary'] >= 3000000]
	high_salary_count = len(high_salary_employees)

	with open(output_filename, 'w', encoding='utf-8', newline='') as file:

		# CSV 컬럼 이름 정의
		fieldnames = ['name', 'base_salary', 'bonus', 'tax_rate', 'total_salary']

		# CSV 라이터 생성
		writer = csv.DictWriter(file, fieldnames=fieldnames)

		# 헤더 행 작성
		writer.writeheader()

		# 데이터 행 작성
		for emp in high_salary_employees:
			writer.writerow(emp)


	#5. 결과 출력 (콘솔)
	#   └─ 요구사항 형식에 맞춰 출력
	# 최종 결과 확인
	now = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
	print(now, f"총 {len(employees)}명 처리완료")
	print(f"평균 급여: {avg_base_salary:,}원 / "
		f"최고: {max_total_salary:,}원 / "
		f"최저: {min_total_salary:,}원 / "
		f"세후 평균 급여: {avg_net_salary:,}원\n")
	print(f"✅ '{output_filename}'에 {high_salary_count}명 저장 완료")
	print("-" * 40)

except Exception as e:
    # 전체 프로세스 중 예상치 못한 오류 발생 시
    error_message = traceback.format_exc()
    print("\n[FATAL ERROR] 급여 정산 중 치명적인 오류 발생:")
    print(error_message)


#6. 로그 파일(payroll.log)에 기록
#   ├─ 실행 시간 (시작, 종료)
#   ├─ 처리한 직원 수
#   ├─ high_salary.csv 저장 수
#   └─ 오류 메시지 (발생 시)
finally:
    end_time = datetime.now()

    log_content = f"""
[급여 정산 프로세스 로그]
========================================
* 실행 시간 (시작): {start_time.strftime('%Y-%m-%d %H:%M:%S')}
* 실행 시간 (종료): {end_time.strftime('%Y-%m-%d %H:%M:%S')}
* 총 실행 시간: {(end_time - start_time).total_seconds():.2f} 초
========================================
* 처리한 직원 수: {processed_count} 명
* high_salary.csv 저장 수: {high_salary_count} 명
* 오류 메시지:
---
{error_message}
---
"""

    with open(log_filename, 'w', encoding='utf-8') as log_file:
        log_file.write(log_content.strip())

    print(f"✅ 로그 파일 '{log_filename}'에 기록 완료.")
