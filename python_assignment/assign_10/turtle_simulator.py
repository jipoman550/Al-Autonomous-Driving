import turtle
import random
import time
import os
import sys

# 구현 계획 1: 초기 설정 및 준비
# 기록 파일 정의
LOG_FILE = "moves.txt"

# 거북이 화면 및 객체 설정 (사용자 입력 기록용)
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.title("거북이 이동 기록 및 재생 시뮬레이터")
screen.bgcolor("ghostwhite")
turtle.hideturtle()  # 메인 거북이는 숨김

main_turtle = turtle.Turtle()
main_turtle.shape("turtle")
main_turtle.speed(0) # 기록 모드에서는 즉시 이동
main_turtle.penup()
main_turtle.color("darkgray")
main_turtle.goto(0, 0)
main_turtle.pendown()

# 가능한 랜덤 색상 리스트
COLORS = ["red", "blue", "green", "purple", "orange", "darkcyan", "saddlebrown", "magenta"]

# 구현 계획 2: 기록 파일 초기화 (기존 내용 삭제)
try:
    with open(LOG_FILE, 'w', encoding='utf-8') as f:
        f.write("# 거북이 이동 기록 파일 (Angle Distance)\n")
    print(f"[초기화 완료] '{LOG_FILE}' 파일이 새로 생성되었습니다.")
except IOError as e:
    print(f"[오류] 파일 초기화 중 오류 발생: {e}")
    sys.exit()

# 구현 계획 3: 이동 기록 함수
def record_move(angle: float, distance: float):
    """주어진 각도와 거리를 파일에 기록하고 메인 거북이를 이동시킵니다."""
    try:
        # 3-1. 파일에 기록
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            log_entry = f"{angle} {distance}\n"
            f.write(log_entry)

        # 3-2. 메인 거북이 실시간 이동
        main_turtle.left(angle)
        main_turtle.forward(distance)

        print(f"[기록 완료] 각도: {angle}°, 거리: {distance} 이동. 파일에 기록됨.")
    except IOError as e:
        print(f"[오류] 파일 쓰기 오류 발생: {e}")
    except turtle.Terminator:
        # 터틀 창이 닫혔을 때 발생하는 오류 처리
        pass
    except Exception as e:
        print(f"[오류] 이동 중 알 수 없는 오류 발생: {e}")


# 구현 계획 4: 경로 재생 함수
def replay_log():
    """파일에 기록된 경로를 읽어 거북이를 재생 모드로 이동시킵니다."""
    try:
        # 4-1. 파일 존재 여부 확인 및 읽기
        if not os.path.exists(LOG_FILE):
            print(f"[경고] '{LOG_FILE}' 파일이 존재하지 않아 재생할 수 없습니다.")
            return

        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f if not line.startswith('#') and line.strip()]

        if not lines:
            print("[경고] 기록된 이동 명령이 없습니다.")
            return

        print(f"\n===== [재생 시작] 총 {len(lines)}회 재생합니다. =====")

        # 4-2. 재생 전용 거북이 객체 생성 및 설정
        replay_turtle = turtle.Turtle()
        replay_turtle.shape("classic")
        replay_turtle.color(random.choice(COLORS)) # 초기 색상 설정
        replay_turtle.speed(2) # 재생 시 속도 조절
        replay_turtle.pensize(2)
        replay_turtle.penup()
        replay_turtle.goto(0, 0) # 시작 위치는 메인 거북이와 동일하게
        replay_turtle.pendown()

        # 4-3. 기록된 명령 순차적 실행
        for i, line in enumerate(lines):
            try:
                angle_str, distance_str = line.split()
                angle = float(angle_str)
                distance = float(distance_str)

                # 4-4. 랜덤 색상 적용 및 이동
                replay_turtle.color(random.choice(COLORS)) # 매 이동마다 랜덤 색상 적용
                replay_turtle.left(angle)
                replay_turtle.forward(distance)

                print(f"  [{i+1}/{len(lines)}] 각도: {angle}° / 거리: {distance} 이동 완료.")

                # 4-5. 짧은 지연 시간 추가 (시뮬레이션 효과)
                time.sleep(0.1)

            except ValueError:
                print(f"[오류] 잘못된 형식의 기록 줄 건너뛰기: '{line}'")
                continue
            except Exception as e:
                 print(f"[오류] 재생 중 알 수 없는 오류 발생: {e}")

        # 4-6. 재생 완료 후 처리
        replay_turtle.hideturtle()
        print("===== [재생 완료] =====")

        # 재생 전용 거북이 객체 제거 (메모리 정리)
        # replay_turtle.clear()
        # replay_turtle.hideturtle()
        # replay_turtle.reset()
        # del replay_turtle # del은 권장되지 않아 clear, hideturtle로 대체

    except IOError as e:
        print(f"[오류] 파일 읽기 오류 발생: {e}")
    except turtle.Terminator:
        # 터틀 창이 닫혔을 때 발생하는 오류 처리
        pass
    except Exception as e:
        print(f"[오류] 재생 중 심각한 오류 발생: {e}")

# 구현 계획 5: 주요 루프 및 사용자 인터페이스
print("\n[프로그램 시작] 거북이 이동 기록 및 재생 시뮬레이터")
print("---------------------------------------------------------")
print("입력 형식: [각도] [거리] (예: 45 100)")
print("특수 명령: 'replay' (경로 재생), 'exit' 또는 'quit' (종료)")
print("---------------------------------------------------------")

try:
    while True:
        try:
            # 사용자 입력 받기
            user_input = screen.textinput("입력 대기", "명령 (각도 거리 / replay / exit):")

            if user_input is None:
                # 사용자가 캔슬 버튼을 누른 경우
                print("[종료] 입력 창 닫힘.")
                break

            command = user_input.strip().lower()

            if command in ['exit', 'quit']:
                # 종료 명령
                break

            elif command == 'replay':
                # 재생 명령
                replay_log()

            else:
                # 이동 명령 (각도 거리) 처리
                parts = command.split()
                if len(parts) == 2:
                    try:
                        angle = float(parts[0])
                        distance = float(parts[1])

                        if distance < 0:
                            print("[오류] 거리는 양수여야 합니다.")
                            continue

                        # 이동 기록 및 실시간 반영 호출
                        record_move(angle, distance)
                    except ValueError:
                        print("[오류] 입력 형식 오류. '각도 거리' 형태로 숫자를 입력해야 합니다.")
                else:
                    print("[오류] 잘못된 명령입니다. '각도 거리', 'replay', 'exit' 중 하나를 입력하세요.")

        except turtle.Terminator:
            # 터틀 창이 닫히면 루프 종료
            break
        except Exception as e:
            print(f"[오류] 알 수 없는 오류 발생: {e}")
            break

except KeyboardInterrupt:
    print("\n[종료] 프로그램 강제 종료.")

finally:
    # 구현 계획 6: 프로그램 종료
    print("\n[종료] 거북이 시뮬레이션을 종료합니다.")

    # 터틀 창이 열려있다면 닫히지 않고 유지하도록 대기
    # main_turtle.hideturtle()
    # screen.bye() # 창을 즉시 닫고 싶을 때 사용

    # `turtle.done()`은 창이 닫힐 때까지 이벤트를 대기시킵니다.
    if turtle.Screen()._RUNNING:
        turtle.done()
