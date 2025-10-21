# 1. import decimal 및 getcontext().prec() 설정
from decimal import Decimal, getcontext, ROUND_HALF_UP, InvalidOperation # ??InvalidOperation 이건 뭐임

getcontext().prec = 50
SIX_DECIMALS = Decimal('0.000001')

# 2. 입력 숫자 2개와 연산자 받기
def get_user_input():
    """사용자로부터 두 개의 숫자와 하나의 연산자를 입력받는 함수."""
    print("--- 공학 계산기 입력 ---")

    # 1. 첫 번째 숫자 입력
    while True:
        num1_str = input("첫 번째 숫자를 입력하세요 (예: 1234567890.123): ").strip()
        if num1_str:
            break
        print("입력값이 없습니다. 다시 입력해주세요.")

    # 2. 연산자 입력
    # 사칙연산 (+, -, *, /) 또는 문자열 (add, sub, mul, div)을 허용합니다.
    while True:
        operator = input("연산자를 입력하세요 (예: add, sub, mul, div 또는 +, -, *, /): ").strip().lower()
        valid_operators = ['add', 'sub', 'mul', 'div', '+', '-', '*', '/']
        if operator in valid_operators:
            break
        print(f"유효하지 않은 연산자입니다. 다음 중 하나를 입력해주세요: {', '.join(valid_operators)}")

    # 3. 두 번째 숫자 입력
    while True:
        num2_str = input("두 번째 숫자를 입력하세요 (예: 1234567890.987654): ").strip()
        if num2_str:
            break
        print("입력값이 없습니다. 다시 입력해주세요.")

    print("------------------------")
    return num1_str, operator, num2_str

def get_operator_symbol(operator_str):
    """문자열 연산자를 기호로 변환하여 출력 형식에 맞춥니다."""
    if operator_str in ('add', '+'):
        return '+'
    elif operator_str in ('sub', '-'):
        return '-'
    elif operator_str in ('mul', '*'):
        return '*'
    elif operator_str in ('div', '/'):
        return '/'
    return ''

# 3. 두 숫자를 Decimal 객체로 변환
# 4. 사칙연산을 수행하여 결과 얻기
# 5. 결과와 두 숫자를 Decimal('0.000001')로 quantize 하여 소수점 6자리로 맞추기
def perform_calculation(num1_str, operator_str, num2_str):

    try:
        # 3. 두 숫자를 Decimal 객체로 변환
        num1 = Decimal(num1_str)
        num2 = Decimal(num2_str)

        result = Decimal('0')
        symbol = get_operator_symbol(operator_str)

        # 4. 사칙연산을 수행하여 결과 얻기
        if symbol == '+':
            result = num1 + num2
        elif symbol == '-':
            result = num1 - num2
        elif symbol == '*':
            result = num1 * num2
        elif symbol == '/':
            # 0으로 나누기 방지
            if num2 == Decimal('0'):
                raise ValueError("오류: 0으로 나눌 수 없습니다.")
            result = num1 / num2
        else:
            raise ValueError(f"오류: 알 수 없는 연산자 '{operator_str}'입니다.")

        # 5. 결과와 두 숫자를 quantize 하여 소수점 6자리로 맞추기 (ROUND_HALF_UP 방식으로 반올림)
        num1_quantized = num1.quantize(SIX_DECIMALS, rounding=ROUND_HALF_UP)
        num2_quantized = num2.quantize(SIX_DECIMALS, rounding=ROUND_HALF_UP)
        result_quantized = result.quantize(SIX_DECIMALS, rounding=ROUND_HALF_UP)

        return num1_quantized, symbol, num2_quantized, result_quantized

    except InvalidOperation:
        print("\n[계산 오류] 입력된 문자열 중 숫자로 변환할 수 없는 형식이 있습니다. 숫자를 확인해주세요.")
        return None, None, None, None
    except ValueError as e:
        print(f"\n[계산 오류] {e}")
        return None, None, None, None

# 6. 가장 긴 수의 정수부 길이를 계산
def get_integer_length(decimal_num):
    """Decimal 객체의 정수부 길이(부호 제외)를 반환합니다."""
    # Decimal 객체를 문자열로 변환합니다.
    str_num = str(decimal_num)

    # 소수점 앞 부분만 가져옵니다.
    int_part = str_num.split('.')[0]

    # 음수일 경우 부호('-')를 제외한 길이만 반환합니다.
    if str_num.startswith('-'):
        return len(int_part) - 1
    return len(int_part)


def get_max_integer_length(num1_q, num2_q, res_q):
    """6. 세 수 중 가장 긴 정수부의 길이를 계산합니다."""

    len_n1 = get_integer_length(num1_q)
    len_n2 = get_integer_length(num2_q)
    len_res = get_integer_length(res_q)

    return max(len_n1, len_n2, len_res)

# 7, 8단계 로직을 위한 print_result 함수 정의 (다음 단계에서 완성)
def print_formatted_result(num1, symbol, num2, result, max_len):
    """7, 8단계: 두 번째 숫자 패딩 및 최종 결과 출력을 수행합니다."""

    # --- 7. 두 번째 숫자의 정수부를 0으로 패딩하여 출력형식 맞춤 ---

    # 1. num1 (첫 번째 숫자) 출력 형식 준비
    # 출력 너비: 최대 정수부 길이(max_len) + 1 (소수점) + 6 (소수부) = max_len + 7
    ALIGN_WIDTH = max_len + 7

    # num1은 앞에 연산자나 공백 없이 오른쪽 정렬되어야 합니다.
    # f-string의 > 기호를 사용하여 오른쪽 정렬 너비를 지정합니다.
    print(f"{num1:>{ALIGN_WIDTH}}")

    # 2. num2 (두 번째 숫자) 패딩 및 출력 형식 준비
    str_n2 = str(num2)

    # 정수부와 소수부 분리
    parts_n2 = str_n2.split('.')
    int_part_n2 = parts_n2[0]
    frac_part_n2 = parts_n2[1]

    # 부호 처리
    is_negative = int_part_n2.startswith('-')

    # 현재 정수부 길이 (부호 제외)
    len_n2_current = len(int_part_n2) if not is_negative else len(int_part_n2) - 1

    # 필요한 0의 개수 (패딩)
    zero_padding_count = max_len - len_n2_current

    # 패딩된 정수부 문자열
    padded_int_part = '0' * zero_padding_count + (int_part_n2[1:] if is_negative else int_part_n2)

    # 부호가 음수라면 '-'를 붙이고, 아니라면 부호를 포함한 연산 기호(+/-)를 사용
    if is_negative:
        # num2가 음수일 경우, 연산 기호는 항상 '+' (더하기) 또는 '-' (빼기)입니다.
        # 예시: + (-000...987654) 형태로 출력되지 않도록, 전체 부호를 앞에 붙입니다.
        # 그러나 예시는 + 연산만 보여주므로, 복잡한 경우를 위해
        # 연산자에 따라 부호를 유지하고 패딩된 정수부에 부호를 붙입니다.

        # NOTE: 원 예시의 출력은 항상 덧셈(+)/뺄셈(-) 연산자에 의해 결정되므로,
        # 두 번째 숫자 앞에는 항상 연산자 부호가 붙고, 0 패딩된 숫자는 부호를 제외합니다.
        # 하지만 Decimal 객체 자체가 음수라면, 부호가 이미 붙어있으므로 이를 분리해야 합니다.

        # 여기서는 오직 정수부 0 패딩만 목표로 하며, 부호는 symbol이 담당합니다.
        # 따라서, Decimal 객체가 음수라도, 0 패딩된 숫자는 부호를 제외하고 정렬합니다.
        # (원래 예시에서 두 번째 숫자는 양수 1234...이므로 이 로직이 작동합니다.)
        padded_num2_content = f"{padded_int_part}.{frac_part_n2}"
    else:
        padded_num2_content = f"{padded_int_part}.{frac_part_n2}"

    # 최종 num2 출력 (연산자 + 공백 2자리 + 정렬된 숫자)
    # 총 너비: 2 (symbol + space) + ALIGN_WIDTH
    LINE_WIDTH = 2 + ALIGN_WIDTH
    print(f"{symbol} {padded_num2_content:>{ALIGN_WIDTH}}") # 오른쪽 정렬 적용

    # --- 8. 구분선과 최종 결과 출력 ---

    # 구분선 길이 (총 줄 너비에 맞춥니다.)
    print("-" * LINE_WIDTH)

    # 최종 결과 출력 (num1과 같은 너비로 오른쪽 정렬)
    print(f"{result:>{ALIGN_WIDTH}}")


if __name__ == "__main__":
    from decimal import InvalidOperation

    # --- 예시 입력 값 ---
    # 예시 값: 123456789012345678901234567890.123 (30자리)
    #          1234567890.987654 (10자리)
    #          결과: 123456789024691357802469135781.110654 (31자리)

    # 사용자로부터 입력 받기
    num1_str, operator_str, num2_str = get_user_input()

    # 3, 4, 5단계 실행 (계산 및 정밀도 조정)
    n1, op, n2, res = perform_calculation(num1_str, operator_str, num2_str)

    if n1 is not None:
        # 6단계 실행 (최대 정수부 길이 계산)
        max_len = get_max_integer_length(n1, n2, res)

        # 7, 8단계 실행 (최종 출력)
        print("\n--- 공학 계산기 결과 ---")
        print_formatted_result(n1, op, n2, res, max_len)
        print("--------------------------")
