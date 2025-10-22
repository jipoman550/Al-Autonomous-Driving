import csv
import sys
from os.path import exists

# 전역 재고 딕셔너리 (상품명: 재고수량)
store = {}
INVENTORY_FILE = "store.csv"

def load_inventory():
	"""프로그램 시작 시 store.csv에서 재고 정보를 로드합니다."""
	global store
	if exists(INVENTORY_FILE):
		try:
			with open(INVENTORY_FILE, mode='r', newline='', encoding='utf-8') as file:
				reader = csv.reader(file)
				# CSV 파일의 각 행을 읽어 딕셔너리에 저장
				for row in reader:
					if len(row) == 2:
						try:
							item = row[0].strip()
							# 재고량은 반드시 정수로 변환
							count = int(row[1].strip())
							store[item] = count
						except ValueError:
							print(f"경고: 재고 수량({row[1]})이 유효하지 않아 항목을 건너뜁니다.")
			print(f"✅ {INVENTORY_FILE}에서 재고 정보를 성공적으로 로드했습니다. (총 {len(store)}개 항목)")
		except Exception as e:
			print(f"❌ 파일 로드 중 오류 발생: {e}")
			store = {}
	else:
		print(f"ℹ️ {INVENTORY_FILE} 파일이 없습니다. 새로운 재고 딕셔너리를 시작합니다.")

def save_inventory():
	"""현재 재고 딕셔너리를 store.csv 파일에 저장합니다."""
	try:
		with open(INVENTORY_FILE, mode='w', newline='', encoding='utf-8') as file:
			writer = csv.writer(file)
			for item, count in store.items():
				# 상품명과 재고량을 CSV 행으로 작성
				writer.writerow([item, count])
		print(f"✅ 저장 완료: {INVENTORY_FILE} (총 {len(store)}개 항목)")
		return True
	except Exception as e:
		print(f"❌ 파일 저장 중 오류 발생: {e}")
		return False

def add_item():
	"""[1] 재고를 추가하거나 수량을 업데이트합니다."""
	print("\n--- [1] 재고 추가/업데이트 ---")
	print("형식: [상품명] [수량] (예: 콜라 15)")

	try:
		user_input = input("입력: ").strip()
		parts = user_input.split()

		if len(parts) < 2:
			print("❌ 입력 형식이 올바르지 않습니다. '상품명 수량' 형식으로 입력해주세요.")
			return

		# 마지막 단어는 수량, 나머지는 상품명으로 간주 (상품명이 여러 단어인 경우 처리)
		count_str = parts[-1]
		item_name = " ".join(parts[:-1])

		try:
			count = int(count_str)
			if count < 0:
				print("❌ 수량은 0 또는 양의 정수여야 합니다.")
				return
		except ValueError:
			print("❌ 수량은 숫자로 입력해야 합니다.")
			return

		# 기존 재고 확인 및 업데이트/추가
		if item_name in store:
			old_count = store[item_name]
			store[item_name] += count
			print(f"✅ OK: {item_name} 재고 {old_count}개 → {store[item_name]}개로 업데이트되었습니다. (+{count})")
		else:
			store[item_name] = count
			print(f"✅ OK: {item_name} 재고 {count}개로 추가되었습니다.")

	except Exception as e:
		print(f"❌ 재고 추가 중 오류 발생: {e}")


def view_inventory():
	"""[2] 전체 재고 또는 특정 상품의 재고를 조회합니다."""
	print("\n--- [2] 재고 조회 ---")

	if not store:
		print("ℹ️ 현재 재고가 비어 있습니다.")
		return

	# 전체 재고 목록 출력
	print(f"=== 전체 재고 목록 (총 {len(store)}개 항목) ===")

	# 가나다순으로 정렬하여 출력
	sorted_items = sorted(store.items())

	for item, count in sorted_items:
		print(f"• {item}: 재고 {count}개")
	print("===================================")

	# 특정 상품 조회 (요구사항 예시 출력에 맞춤)
	search_item = input("특정 상품 재고를 조회하시겠습니까? (상품명 입력, 엔터 시 건너뛰기): ").strip()
	if search_item:
		if search_item in store:
			print(f"조회: {search_item} 재고 {store[search_item]}개")
		else:
			print(f"❌ {search_item} 상품은 재고 목록에 없습니다.")


def delete_item():
	"""[3] 재고 목록에서 특정 상품을 삭제합니다."""
	print("\n--- [3] 재고 삭제 ---")
	item_name = input("삭제할 상품명을 입력하세요: ").strip()

	if not item_name:
		print("❌ 삭제할 상품명을 입력해야 합니다.")
		return

	if item_name in store:
		# 사용자에게 삭제 여부를 확인
		confirm = input(f"'{item_name}'(재고 {store[item_name]}개)을(를) 정말 삭제하시겠습니까? (y/n): ").lower()
		if confirm == 'y':
			del store[item_name]
			print(f"✅ OK: {item_name} 상품이 재고 목록에서 삭제되었습니다.")
		else:
			print(f"ℹ️ {item_name} 삭제가 취소되었습니다.")
	else:
		# 예시 출력: 사이다 → 없음 에 맞춤
		print(f"❌ {item_name}: 없음")


def run_cli():
	"""메인 CLI 루프를 실행합니다."""
	print("====================================")
	print("    🛒 편의점 재고 관리 CLI (CRUD)    ")
	print("====================================")

	# 1. 프로그램 시작 시 재고 로드
	load_inventory()

	while True:
		print("\n--- 메뉴 ---")
		print("[1]추가 [2]조회 [3]삭제 [4]저장 [5]종료")

		choice = input("선택: ").strip()

		if choice == '1':
			add_item()
		elif choice == '2':
			view_inventory()
		elif choice == '3':
			delete_item()
		elif choice == '4':
			# 4. 저장 (명시적 저장)
			save_inventory()
		elif choice == '5':
			# 5. 종료 시 자동 저장 및 프로그램 종료
			print("\n프로그램을 종료합니다.")
			print("종료 전 재고 정보를 자동으로 저장합니다...")
			if save_inventory():
				print("안녕히 가세요!")
			sys.exit(0)
		else:
			print("❌ 잘못된 메뉴 선택입니다. 1부터 5 사이의 숫자를 입력해주세요.")

if __name__ == "__main__":
	run_cli()
