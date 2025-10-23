import os

# 1. 상수 정의
# 암호화/복호화에 사용할 치환 키
CIPHER_KEY = 100
# 암호화된 데이터를 저장할 파일 이름
SECURE_FILE = "secure.txt"
# 암호화된 코드들을 구분할 구분자
DELIMITER = ","

def encrypt_string(plaintext: str) -> str:
	"""
	2. 암호화 함수: 입력 문자열을 치환 암호화합니다.
	각 문자의 ord 값에 CIPHER_KEY를 더하고, 쉼표로 연결하여 반환합니다.
	"""
	encrypted_codes = []
	for char in plaintext:
		# 각 문자의 아스키 코드 값에 키를 더함
		encrypted_value = ord(char) + CIPHER_KEY
		# 리스트에 숫자로 저장
		encrypted_codes.append(str(encrypted_value))

	# 쉼표(DELIMITER)로 구분된 하나의 문자열로 만들어 반환
	return DELIMITER.join(encrypted_codes)

def decrypt_string(encrypted_text: str) -> str:
	"""
	3. 복호화 함수: 암호화된 문자열을 원래대로 복호화합니다.
	쉼표로 분리된 각 숫자에 CIPHER_KEY를 빼고, chr() 함수로 문자를 복원합니다.
	"""
	decrypted_chars = []
	# 쉼표로 구분된 암호 코드를 리스트로 분리
	encrypted_codes = encrypted_text.split(DELIMITER)

	for code_str in encrypted_codes:
		try:
			# 빈 문자열을 걸러냄 (예: 마지막에 쉼표가 있을 경우)
			if not code_str:
				continue

			# 문자열 형태의 숫자를 정수로 변환
			encrypted_value = int(code_str)
			# 키 값을 빼서 원래의 아스키 코드 값으로 복원
			original_value = encrypted_value - CIPHER_KEY
			# chr() 함수로 아스키 코드 값을 문자로 변환하여 추가
			decrypted_chars.append(chr(original_value))
		except ValueError:
			# 숫자로 변환할 수 없는 데이터는 무시하고 오류 출력
			print(f"[경고] 유효하지 않은 암호 코드 발견: '{code_str}'")

	# 복원된 문자들을 하나의 문자열로 합쳐 반환
	return "".join(decrypted_chars)

def save_data():
	"""
	4. 저장 기능: 사용자 입력을 받아 암호화하여 파일에 저장합니다.
	"""
	print("\n--- [1] 데이터 저장 ---")
	user_input = input("암호화하여 저장할 내용을 입력하세요: ")

	if not user_input:
		print("[알림] 입력된 내용이 없어 저장을 취소합니다.")
		return

	# 입력 문자열 암호화
	encrypted_data = encrypt_string(user_input)

	try:
		# 파일에 쓰기 모드('w')로 저장
		with open(SECURE_FILE, 'w', encoding='utf-8') as f:
			f.write(encrypted_data)

		# 예시 출력 형식에 맞게 출력
		print(f"\n저장 완료: {SECURE_FILE} ({len(encrypted_data)} chars)")
	except IOError as e:
		print(f"[오류] 파일 저장 중 문제가 발생했습니다: {e}")

def view_data():
	"""
	5. 보기 기능: 파일에서 데이터를 읽어 복호화한 후 내용을 출력합니다.
	"""
	print("\n--- [2] 암호화된 데이터 보기 ---")

	# 파일 존재 여부 확인 및 예외 처리
	if not os.path.exists(SECURE_FILE):
		print(f"[알림] 저장된 파일 '{SECURE_FILE}'을 찾을 수 없습니다. (먼저 [1] 저장을 수행하세요)")
		return

	try:
		# 파일에서 읽기 모드('r')로 데이터 로드
		with open(SECURE_FILE, 'r', encoding='utf-8') as f:
			encrypted_data = f.read()

		if not encrypted_data:
			print(f"[알림] 파일 '{SECURE_FILE}'에 내용이 없습니다.")
			return

		# 암호화된 데이터 복호화
		decrypted_text = decrypt_string(encrypted_data)

		# 복호화된 내용 출력 (예시 출력 형식 준수)
		print("복호화 내용:")
		print(decrypted_text)

	except IOError as e:
		print(f"[오류] 파일 읽기 중 문제가 발생했습니다: {e}")
	except Exception as e:
		print(f"[오류] 복호화 처리 중 예상치 못한 오류 발생: {e}")


def main():
	"""
	6. 메인 루프: 메뉴를 표시하고 사용자 입력을 처리하여 기능을 실행합니다.
	"""
	print("----- 간단 암·복호화 메모장 (치환 암호) -----")

	running = True
	while running:
		print("\n-------------------------------------")
		print("[1] 저장 | [2] 보기 | [3] 종료")
		choice = input("선택: ").strip()

		if choice == '1':
			save_data()
		elif choice == '2':
			view_data()
		elif choice == '3':
			print("\n프로그램을 종료합니다. 안녕히 가세요.")
			running = False
		else:
			print("[경고] 잘못된 메뉴 선택입니다. 1, 2, 3 중 하나를 입력해 주세요.")

if __name__ == "__main__":
	main()
