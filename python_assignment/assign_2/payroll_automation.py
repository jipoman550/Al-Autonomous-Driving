#1. employees.csv 파일 읽기
#   └─ 헤더 행 건너뛰고 각 직원 데이터 파싱
# 파일 열기
with open('employees.csv', 'r', encoding='utf-8') as file:
	# 첫 번째 줄(헤더) 읽고 건너뛰기
	header = file.readline()

	# 나머지 줄들 읽기
	employees = []
	for line in file:
		# 각 줄의 줄바꿈 문자 제거
		line = line.strip()

		# 빈 줄은 건너뛰기
		if not line:
			continue

		# 쉼표로 구분된 데이터 분리
		parts = line.split(',')

		# 각 항목을 변수에 저장
		name = parts[0]
		base_salary = int(parts[1])
		bonus = int(parts[2])
		tax_rate = float(parts[3])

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

#3. 통계 계산 (모든 직원 기준)
#   ├─ 평균 급여: 모든 base_salary의 평균
#   ├─ 최고 급여: 최대 total_salary
#   ├─ 최저 급여: 최소 total_salary
#   └─ 세후 평균 급여: 모든 total_salary의 평균
# 평균 급여
avg_base_salary = sum(emp['base_salary'] for emp in employees) // len(employees)

# 최고 급여
max_total_salary = max(emp['total_salary'] for emp in employees)

# 최저 급여
min_total_salary = min(emp['total_salary'] for emp in employees)

# 세후 평균 급여
avg_net_salary = sum(emp['total_salary'] for emp in employees) // len(employees)

#5. 결과 출력 (콘솔)
#   └─ 요구사항 형식에 맞춰 출력
# 최종 결과 확인
from datetime import datetime

now = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
print(now, f"총 {len(employees)}명 처리완료")
print(f"평균 급여: {avg_base_salary:,}원 / "
		f"최고: {max_total_salary:,}원 / "
		f"최저: {min_total_salary:,}원 / "
		f"세후 평균 급여: {avg_net_salary:,}원\n")

#4. high_salary.csv 저장
#   └─ total_salary >= 3,000,000인 직원만 필터링해서 저장
import csv

high_salary_employees = [emp for emp in employees if emp['total_salary'] >= 3000000]

with open('high_salary.csv', 'w', encoding='utf-8', newline='') as file:

	# CSV 컬럼 이름 정의
	fieldnames = ['name', 'base_salary', 'bonus', 'tax_rate', 'total_salary']

	# CSV 라이터 생성
	writer = csv.DictWriter(file, fieldnames=fieldnames)

	# 헤더 행 작성
	writer.writeheader()

	# 데이터 행 작성
	for emp in high_salary_employees:
		writer.writerow(emp)

print(f"✅ high_salary.csv에 {len(high_salary_employees)}명 저장됨")


#6. 로그 파일(payroll.log)에 기록
#   ├─ 실행 시간 (시작, 종료)
#   ├─ 처리한 직원 수
#   ├─ high_salary.csv 저장 수
#   └─ 오류 메시지 (발생 시)