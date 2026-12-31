# 사각형면적, 원의면적, 삼각형의 면적을 구하는 함수를 만들고
'''
[출력형식]
1. 사각형(가로 * 세로)
2. 원(지름 * 3.14)
3. 삼각형(밑변 * 높이 / 2)
0. 종료
- 면적을 구할 도형을 선택하세요.
- 도형에 따라 각각의 값을 입력
'''


# 라인 구분 줄 출력하기
def line_print():
    print("")
    print("*"*50)
    print("")


def box(value1, value2):
    sum1 = value1 + value2

def circle(value1):
    sum = value1 * 3.14

def trai(value1, value2):
    sum = value1 * value2

def input_sq():
    print("1. 사각형\n2. 원\n3. 삼각형\n4. 0 종료")
    choice = int(input("- 면적을 구할 도형을 선택하세요. "))

    line_print()

    if choice == 0:
        return None
    
    value1 = input("수치를 입력하세요. ").split()

    total = 1

    if choice == 1:
        for j in range(len(value1)):
            total *= int(value1[j])
        
        print("사각형의 면적 : ", total)
    elif choice == 2:
        total = int(value1[0]) * 3.14
        print("원의 면적 : ", total)
    elif choice == 3:
        for j in range(len(value1)):
            total *= int(value1[j])
            total = total / 2
                
        print("삼각형의 면적 : ", total)

    print("")
    input_sq()



input_sq()

    


'''
def circle():
    value1 = int(input("수치1를 입력하세요. "))
    circle_sum = value1 * value2
    print(f"도형의 면적은 ", circle_sum)

def main():
    while True: #break 될 때까지 무한반복
        print(")

        sel = input("")
        if sel == "1":
            함수호출()
        else:
            break

'''