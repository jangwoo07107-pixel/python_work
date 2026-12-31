# 라인 구분 줄 출력하기
def line_print():
    print("")
    print("*"*50)
    print("")


def calc(opr_in, value_1):    
    if opr_in == 1:
        total = 0
        print("더하기",end="\t")
        for j in range(len(value_1)):
            total += int(value_1[j])
    elif opr_in == 2:
        total = 1
        print("곱하기",end="\t")
        for k in range(len(value_1)):
            total = total * int(value_1[k])
    elif opr_in == 3:
        total = 0
        print("빼기",end="\t")
        for n in range(len(value_1)):
            total = total - int(value_1[n])
    elif opr_in == 4:
        total = 1
        print("나누기",end="\t")
        for m in range(len(value_1)):
            total = total / int(value_1[m])
    else:
        print("연산자가 잘 못 선택되었습니다.")

    print("계산 결과 => ", total)

value_1 = []

opr_in = int(input("******* 미니 계산기 *******\n1. 더하기(+)\n2. 곱하기(*)\n3. 빼기(-)\n4. 나누기(/)\n연산자를 선택하세요. "))
value_1 = input("숫자를 입력하세요. ").split()

print()

# print(value_1)
# print(len(value_1))

calc(opr_in, value_1)

line_print()