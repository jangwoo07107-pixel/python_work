'''
1. 컴퓨터가 주사위를 던진다.
2. 사람이 주사위를 던진다.
3. 큰수가 나온쪽이 이긴다.
'''

import random
data = {} #함수들이 이 변수를 가지고 공유, 컴퓨터가 생성한 값, 사람이 입력한 값, 결과

def game_input():
    data["computer"] = random.randint(1,6)
    data["person"] = int(input("1 ~ 6 사이 숫자를 선택하세요."))

    game_winner()

def game_winner():
    if data["computer"] > data["person"]:
        data["winner"] = "컴퓨터 승"
    elif data["computer"] < data["person"]:
        data["winner"] = "사람 승"
    else:
        data["winner"] = "무승부"

    game_data()

def game_data():
    print(f"컴퓨터 : {data["computer"]}, 사람 : {data["person"]}, 결과 : {data["winner"]}")


game_input()
