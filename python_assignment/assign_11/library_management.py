import datetime
from typing import List, Optional

# A-1. Book 클래스 설계: 도서 정보를 담는 객체
class Book:
    """도서 정보를 담는 클래스"""
    def __init__(self, isbn: str, title: str, author: str, stock: int):
        self.isbn = isbn  # 국제 표준 도서 번호 (Primary Key 역할)
        self.title = title  # 도서 제목
        self.author = author  # 저자
        self.stock = stock  # 현재 재고 수량

    def __repr__(self) -> str:
        """객체를 문자열로 표현하여 디버깅 및 출력에 사용"""
        return f"Book(ISBN={self.isbn}, Title='{self.title}', Stock={self.stock})"

# A-2. Member 클래스 설계: 회원 정보를 담는 객체
class Member:
    """회원 정보를 담는 클래스"""
    def __init__(self, mid: str, name: str):
        self.mid = mid  # 회원 ID (Primary Key 역할)
        self.name = name  # 회원 이름

    def __repr__(self) -> str:
        """객체를 문자열로 표현하여 디버깅 및 출력에 사용"""
        return f"Member(MID={self.mid}, Name='{self.name}')"

# A-3. LibrarySystem 클래스 설계: 핵심 운영 로직을 담당하는 컨트롤러
class LibrarySystem:
    """도서 대출 및 반납 관리를 위한 시스템 클래스"""

    # B-1. __init__: 도서, 회원 딕셔너리 초기화 및 이력 파일 경로 설정
    def __init__(self, history_filename: str = 'loan_history.txt'):
        self.books: dict[str, Book] = {}    # Key: isbn, Value: Book 객체
        self.members: dict[str, Member] = {}  # Key: mid, Value: Member 객체
        self.history_file = history_filename

        # 파일 초기화 (이전 실행 기록 삭제)
        with open(self.history_file, 'w', encoding='utf-8') as f:
            f.write(f"--- 도서 대출 관리 시스템 이력 ({datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}) ---\n")

    # 유틸리티 함수: 도서 및 회원 등록
    def add_book(self, book: Book):
        self.books[book.isbn] = book
        print(f"✅ 도서 등록 완료: {book.title} (재고: {book.stock})")

    def add_member(self, member: Member):
        self.members[member.mid] = member
        print(f"✅ 회원 등록 완료: {member.name} (ID: {member.mid})")

    # B-2. _record_history: 대출/반납 이력을 파일에 기록 (Append)
    def _record_history(self, action: str, member: Member, book: Book, memo: str = ""):
        """대출 또는 반납 이력을 텍스트 파일에 기록"""
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log_entry = (
            f"[{timestamp}] {action}: "
            f"[MID={member.mid}] (ISBN={book.isbn}) '{book.title}' {memo}\n"
        )
        try:
            with open(self.history_file, 'a', encoding='utf-8') as f:
                f.write(log_entry)
        except IOError:
            print(f"❗️ 오류: 이력 파일 ({self.history_file})에 기록할 수 없습니다.")

    # B-3. loan: 도서 대출 기능 구현
    def loan(self, mid: str, isbn: str):
        """회원 ID와 도서 ISBN을 받아 도서를 대출합니다."""
        member = self.members.get(mid)
        book = self.books.get(isbn)

        # 1. Book과 Member의 존재 여부 확인
        if not member:
            print(f"❌ 대출 실패: 회원 ID '{mid}'를 찾을 수 없습니다.")
            return
        if not book:
            print(f"❌ 대출 실패: 도서 ISBN '{isbn}'를 찾을 수 없습니다.")
            return

        # 2. 재고(stock)가 1 이상인지 확인
        if book.stock >= 1:
            old_stock = book.stock
            # 3. 성공 시: stock 1 감소, 이력 기록, 성공 메시지 출력
            book.stock -= 1
            self._record_history("대출", member, book, f"재고: {old_stock} → {book.stock}")
            print(f"대출 성공: [MID={member.mid}] (ISBN={book.isbn}) '{book.title}'")
            print(f"재고: {old_stock} → {book.stock}")
        else:
            # 4. 실패 시: 실패 메시지 출력
            print(f"❌ 대출 실패: (ISBN={book.isbn}) '{book.title}'의 재고가 없습니다. (현재 재고: 0)")

    # B-4. return_book: 도서 반납 기능 구현
    def return_book(self, mid: str, isbn: str):
        """회원 ID와 도서 ISBN을 받아 도서를 반납합니다."""
        member = self.members.get(mid)
        book = self.books.get(isbn)

        # 1. Book과 Member의 존재 여부 확인
        if not member:
            print(f"❌ 반납 실패: 회원 ID '{mid}'를 찾을 수 없습니다.")
            return
        if not book:
            print(f"❌ 반납 실패: 도서 ISBN '{isbn}'를 찾을 수 없습니다.")
            return

        old_stock = book.stock
        # 2. 성공 시: stock 1 증가, 이력 기록, 완료 메시지 출력
        book.stock += 1
        self._record_history("반납", member, book, f"재고: {old_stock} → {book.stock}")
        print(f"반납 완료: [MID={member.mid}] (ISBN={book.isbn})")
        print(f"재고: {old_stock} → {book.stock}")

    # B-5. find_by_title: 제목 부분 검색 기능 구현
    def find_by_title(self, keyword: str) -> List[Book]:
        """제목 키워드를 포함하는 모든 도서를 검색하여 리스트로 반환합니다."""
        keyword_lower = keyword.lower()
        matching_books: List[Book] = []

        print(f"\n--- 도서 제목 검색 결과: '{keyword}' ---")

        for book in self.books.values():
            # 대소문자 구분 없이 부분 검색
            if keyword_lower in book.title.lower():
                matching_books.append(book)
                print(f"  > [ISBN: {book.isbn}] {book.title} (재고: {book.stock})")

        if not matching_books:
            print(f"  > 검색된 도서가 없습니다.")

        return matching_books

# C-1. 초기 데이터 생성 및 LibrarySystem 인스턴스화
if __name__ == "__main__":

    print("==============================================")
    print("      도서관 대출 관리 시스템 (OOP 기반) 시작")
    print("==============================================")

    library = LibrarySystem()
    print(f"📖 대출 이력 파일: '{library.history_file}'가 초기화되었습니다.\n")

    # 초기 도서 등록
    book1 = Book("978-1", "파이썬 기초", "김철수", 2)
    book2 = Book("978-2", "객체지향 디자인 패턴", "이영희", 1)
    book3 = Book("978-3", "데이터 분석 개론", "박민준", 5)
    book4 = Book("978-4", "PYTHON 웹 프로그래밍", "최지우", 3)

    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    library.add_book(book4)

    print("-" * 40)

    # 초기 회원 등록
    member1 = Member("U001", "홍길동")
    member2 = Member("U002", "김철수")

    library.add_member(member1)
    library.add_member(member2)

    print("\n" + "=" * 40 + "\n")

    # C-2. 핵심 기능 테스트 및 검증

    # 1. 성공적인 대출 (예시 출력 1)
    print("1. [U001] 회원의 '파이썬 기초' 대출 시도 (재고 2 → 1)")
    library.loan("U001", "978-1")

    print("-" * 40)

    # 2. 재고 부족으로 인한 대출 실패
    print("2. [U002] 회원의 '객체지향 디자인 패턴' 대출 시도 (현재 재고 1)")
    library.loan("U002", "978-2") # 성공 (재고 1 → 0)

    print("--- 재고 소진 후 대출 시도 ---")
    library.loan("U001", "978-2") # 실패 (재고 0)

    print("-" * 40)

    # 3. 도서 제목 검색 (부분 검색 테스트)
    library.find_by_title("python")
    library.find_by_title("기초")
    library.find_by_title("없는 책")

    print("\n" + "=" * 40 + "\n")

    # 4. 성공적인 반납 (예시 출력 2)
    print("4. [U002] 회원의 '객체지향 디자인 패턴' 반납 시도 (재고 0 → 1)")
    library.return_book("U002", "978-2")

    print("-" * 40)

    # 5. 존재하지 않는 회원/도서 처리
    print("5. 존재하지 않는 ISBN으로 대출 시도")
    library.loan("U001", "999-9")

    print("\n==============================================")
    print("✅ 모든 작업 완료. loan_history.txt 파일에 기록되었습니다.")
    print("==============================================")

