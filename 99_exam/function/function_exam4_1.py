# 라인 구분 줄 출력하기
def line_print():
    print("")
    print("*"*50)
    print("")


# 사각형 면적
def box(width, height):
    return width * height


# 원 면적
def circle(diameter):
    radius = diameter / 2           # // 는 소수점이하 절삭, 정수만
    return radius * radius * 3.14


# 삼각형 면적
def trai(base, height):
    return base * height / 2


def input_sq():
    print("1. 사각형\n2. 원\n3. 삼각형\n0. 종료")
    choice = int(input("- 면적을 구할 도형을 선택하세요. "))

    line_print()

    if choice == 0:
        return    # 함수를 끝냅니다

    if choice == 1:
        width = int(input("가로를 입력하세요. "))
        height = int(input("세로를 입력하세요. "))
        print("사각형의 면적 :", box(width, height))
    elif choice == 2:
        diameter = int(input("지름을 입력하세요. "))
        print("원의 면적 :", circle(diameter))
    elif choice == 3:
        base = int(input("밑변을 입력하세요. "))
        height = int(input("높이를 입력하세요. "))
        print("삼각형의 면적 :", trai(base, height))
    else:
        print("잘못 선택했습니다.")

    line_print()
    input_sq()    # 다시 메뉴로 돌아갑니다


input_sq()

'''
- 0을 선택하면 return을 만나 더 이상 input_sq()를 호출하지 않고 끝납니다.
- 함수가 자기 자신을 호출하는 것을 재귀 호출이라고 합니다. 이런 간단한 메뉴에는 괜찮지만, 천 번 가까이 반복하면 오류가 납니다. 나중에 while을 배우면 바꿔 보세요.
'''



'''
while 문 사용 예제


# 라인 구분 줄 출력하기
def line_print():
    print("")
    print("*" * 50)
    print("")


# 사각형 면적
def box(width, height):
    return width * height


# 원 면적
def circle(diameter):
    radius = diameter / 2
    return radius * radius * 3.14


# 삼각형 면적
def trai(base, height):
    return base * height / 2


def input_sq():
    while True:
        print("1. 사각형\n2. 원\n3. 삼각형\n0. 종료")
        choice = int(input("- 면적을 구할 도형을 선택하세요. "))

        line_print()

        if choice == 0:
            break
        elif choice == 1:
            width = int(input("가로를 입력하세요. "))
            height = int(input("세로를 입력하세요. "))
            print("사각형의 면적 :", box(width, height))
        elif choice == 2:
            diameter = int(input("지름을 입력하세요. "))
            print("원의 면적 :", circle(diameter))
        elif choice == 3:
            base = int(input("밑변을 입력하세요. "))
            height = int(input("높이를 입력하세요. "))
            print("삼각형의 면적 :", trai(base, height))
        else:
            print("잘못 선택했습니다.")

        line_print()


input_sq()

바뀐 점
- 계산 함수: 각 함수가 계산한 값을 return으로 돌려주고, input_sq()는 그 값을 출력합니다.
- 입력: 값을 하나씩 따로 받으므로 split()과 for문이 필요 없습니다.
- 반복: 함수가 자기 자신을 다시 부르는 대신 while True로 반복하고, 0을 입력하면 break로 끝냅니다.
'''