'''
주사위 베팅 게임 (function_exam2.py 발전판)

[게임 규칙]
1. 1,000점을 가지고 시작한다.
2. 매 라운드마다 점수를 베팅한다. (0을 입력하면 게임 종료)
3. 컴퓨터와 사람이 주사위를 2개씩 던진다.
4. 주사위 합이 큰 쪽이 이긴다.
   - 이기면 베팅한 점수를 얻고, 지면 잃는다. 비기면 그대로다.
   - 더블(두 눈이 같음)로 이기면 2배를 얻는다.
5. 점수가 0이 되거나 5라운드가 끝나면 게임이 끝난다.

[프로그램 흐름]
play_game()                  게임 전체를 진행
 ├─ input_bet()              베팅 점수 입력받기
 ├─ play_round()             한 라운드 진행
 │   ├─ roll_dice()          주사위 던지기
 │   ├─ judge()              승패 판정
 │   ├─ calc_point()         얻거나 잃는 점수 계산
 │   └─ print_round()        라운드 결과 출력
 └─ print_summary()          최종 전적 출력
'''

import random

# 상수 : 프로그램 실행 중에 바꾸지 않는 값은 대문자로 쓰는 것이 관례
START_POINT = 1000
MAX_ROUND = 5
DICE_COUNT = 2

# 주사위 눈(key)에 해당하는 모양(value)
DICE_SHAPE = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}


# 구분선 출력 : char="=" 는 기본값 매개변수 (값을 안 넘기면 "=" 사용)
def line_print(char="="):
    print(char * 45)


# 주사위를 count개 던져서 리스트로 반환
def roll_dice(count):
    return [random.randint(1, 6) for _ in range(count)]


# 더블인지 확인 : set은 중복을 제거하므로 모두 같은 눈이면 길이가 1
def is_double(dice):
    return len(set(dice)) == 1


# 주사위 리스트를 보기 좋은 문자열로 변환
def dice_to_text(dice):
    shapes = " ".join([DICE_SHAPE[number] for number in dice])
    return f"{shapes}  {dice} = {sum(dice)}"


# 올바른 베팅 점수를 입력할 때까지 반복해서 물어본다
def input_bet(point):
    while True:
        text = input(f"베팅할 점수 (1 ~ {point}, 종료는 0) : ").strip()

        # isdecimal() : 문자열이 숫자로만 되어 있으면 True
        if not text.isdecimal():
            print("숫자만 입력하세요.")
            continue  # 아래 코드를 건너뛰고 반복문 처음으로

        bet = int(text)

        if bet > point:
            print("가진 점수보다 많이 걸 수 없습니다.")
            continue

        return bet  # return을 만나면 반복문과 함수가 함께 끝난다


# 승패 판정 : 화면 출력 없이 결과만 돌려준다
def judge(computer_dice, person_dice):
    computer_total = sum(computer_dice)
    person_total = sum(person_dice)

    if person_total > computer_total:
        return "승"
    elif person_total < computer_total:
        return "패"
    return "무"


# 이번 라운드에서 얻거나(+) 잃는(-) 점수 계산
def calc_point(result, bet, person_dice):
    if result == "승":
        if is_double(person_dice):
            return bet * 2
        return bet
    elif result == "패":
        return -bet
    return 0


# 한 라운드의 결과(딕셔너리)를 출력
def print_round(record):
    print(f"컴퓨터 : {dice_to_text(record['computer'])}")
    print(f"사  람 : {dice_to_text(record['person'])}")
    line_print("-")

    messages = {"승": "이겼습니다!", "패": "졌습니다.", "무": "비겼습니다."}
    print(f"{messages[record['result']]} ({record['change']:+}점)")

    if record["result"] == "승" and is_double(record["person"]):
        print("더블 보너스! 2배 획득")


# 한 라운드를 진행하고, 결과를 딕셔너리로 반환
def play_round(bet):
    computer_dice = roll_dice(DICE_COUNT)
    input("Enter 키를 누르면 주사위를 던집니다.")
    person_dice = roll_dice(DICE_COUNT)

    result = judge(computer_dice, person_dice)

    record = {
        "computer": computer_dice,
        "person": person_dice,
        "result": result,
        "change": calc_point(result, bet, person_dice),
    }

    print_round(record)
    return record


# 모든 라운드 기록을 이용해 최종 결과 출력
def print_summary(history, point):
    line_print()
    print("게임 결과")
    line_print()

    if not history:  # 빈 리스트는 False로 판단된다
        print("진행한 라운드가 없습니다.")
        return  # 반환값 없이 함수만 끝낸다

    results = [record["result"] for record in history]

    # enumerate(목록, 1) : 1부터 번호를 붙여 가며 꺼낸다
    for number, record in enumerate(history, 1):
        print(
            f"{number}라운드 : 컴퓨터 {sum(record['computer']):2} / "
            f"사람 {sum(record['person']):2} → {record['result']} "
            f"({record['change']:+}점)"
        )

    line_print("-")
    print(f"전적 : {results.count('승')}승 {results.count('패')}패 {results.count('무')}무")
    print(f"승률 : {results.count('승') / len(results) * 100:.1f}%")
    print(f"최종 점수 : {point:,}점 (시작 대비 {point - START_POINT:+,}점)")


# 게임 전체 진행
def play_game():
    point = START_POINT  # 지역 변수 : 이 함수 안에서만 사용
    history = []         # 라운드 기록(딕셔너리)을 모아두는 리스트

    line_print()
    print("주사위 베팅 게임을 시작합니다.")

    for round_number in range(1, MAX_ROUND + 1):
        line_print()
        print(f"[{round_number} / {MAX_ROUND} 라운드]  현재 점수 : {point:,}점")

        bet = input_bet(point)
        if bet == 0:
            break

        record = play_round(bet)
        history.append(record)
        point += record["change"]

        if point <= 0:
            print("점수를 모두 잃었습니다.")
            break

    print_summary(history, point)


# 이 파일을 직접 실행했을 때만 게임 시작 (다른 파일에서 import 하면 실행 안 됨)
if __name__ == "__main__":
    play_game()
