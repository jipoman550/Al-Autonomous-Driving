import random
import string

# ----------------------------------------------------------------------
# 1. 비밀번호 생성기 (Generator)
# ----------------------------------------------------------------------

def generate_password(length=12):
	"""
	지정된 길이의 랜덤 비밀번호를 생성합니다. (영문 대/소문자 + 숫자 혼합)

	:param length: 생성할 비밀번호의 길이 (기본값: 12)
	:return: 생성된 비밀번호 문자열
	"""
	# 요구사항: 영대문자, 영소문자, 숫자 혼합
	LOWERCASE = string.ascii_lowercase
	UPPERCASE = string.ascii_uppercase
	DIGITS = string.digits

	# 모든 가능한 문자를 하나의 집합으로 결합
	CHARACTERS = LOWERCASE + UPPERCASE + DIGITS

	# 주의: 이 로직은 각 문자 유형이 최소 1개씩 포함된다는 것을 보장하지는 않습니다.
	# 하지만 요구사항에 따라 전체 집합에서 무작위로 선택하는 '혼합 생성'을 구현합니다.
	# (더 엄격한 보안을 위해서는 각 유형에서 최소 1개씩 먼저 뽑는 로직이 필요합니다.)

	# CHARACTERS 집합에서 length만큼 무작위 문자를 선택
	password = "".join(random.choices(CHARACTERS, k=length))

	return password

# ----------------------------------------------------------------------
# 2. 비밀번호 검증기 (Validator)
# ----------------------------------------------------------------------

def validate_password(password):
	"""
	입력된 비밀번호가 보안 규칙을 만족하는지 검증하고 결과를 반환합니다.

	규칙:
	1. 길이 8자 이상
	2. 영문(대/소문자) 또는 숫자로만 구성 (특수문자 불허)

	:param password: 검증할 비밀번호 문자열
	:return: 검증 결과 메시지 (규칙 통과 또는 실패 사유)
	"""

	# 1. 길이 검사: 8자 미만인지 확인
	if len(password) < 8:
		return f'규칙 미달: "{password}" -> 길이 부족 ({len(password)}자). 최소 8자 이상이어야 합니다.'

	# 2. 문자 유형 검사: 영문과 숫자 외의 문자가 포함되었는지 확인 (특수문자 불허)
	# str.isalnum()은 문자열이 영문자(a-z, A-Z) 또는 숫자(0-9)로만 구성되어 있고,
	# 최소한 하나의 문자가 있을 때 True를 반환합니다.
	if not password.isalnum():
		return f'규칙 미달: "{password}" -> 문자 유형 오류. 영문 또는 숫자만 허용됩니다. 특수문자를 제거해 주세요.'

	# 모든 검사를 통과
	return f'규칙 통과: "->{password}"'

# ----------------------------------------------------------------------
# 프로그램 실행 및 예시 출력
# ----------------------------------------------------------------------

if __name__ == "__main__":
	print("=========================================")
	print("🔒 비밀번호 생성 및 검증기 실행")
	print("=========================================")

	# A. 비밀번호 생성 예시 (기본 길이 12)
	generated_pwd = generate_password()
	print("\n[1. 비밀번호 생성기 결과]")
	print(f"  > 요구 길이(12)로 생성된 비밀번호: {generated_pwd}")
	print(f"  > 생성 비밀번호 길이 확인: {len(generated_pwd)}자")


	# B. 비밀번호 검증 예시
	print("\n[2. 비밀번호 검증기 결과]")

	test_cases = [
		"abc123",        # 길이 부족 (요구사항 예시)
		"Abc12345",      # 규칙 통과 (요구사항 예시)
		"Password!",     # 특수문자 포함 (추가 테스트)
		"GoodPass88"     # 규칙 통과 (추가 테스트)
	]

	for pwd in test_cases:
		result = validate_password(pwd)
		print(f'  > 검증: "{pwd}" -> {result.split("->")[1].strip()}')

	print("\n=========================================")
