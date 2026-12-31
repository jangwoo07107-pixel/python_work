# 라인 구분 줄 출력하기
def line_print():
    print("")
    print("*"*50)
    print("")

'''
문제1) 정수를 하나 받아가서 짝수면 True를 아니면 False를 반환하는 함수
문제2) 정수를 받아가서 그 값이 음수거나 0이면 return None를 하고 양수이면 그 값까지의 합을 구하여
      반환한는 함수
문제3) 점수를 받아가서 등급을 구하는 함수
       90점 이상 A, 80점 이상 B, 70점 이상 C, 60점 이상 D, 나머지 F를 반환하는 함수
'''


# 문제1
# def exam_1(values):
#     if values % 2 == 0:
#         return True
#     return False

line_print()


def exam_1(values):
    return values % 2 == 0

values_1 = int(input("숫자를 입력하세요. "))
print("리턴 값 : ", exam_1(values_1))

line_print()

import random

# 문제2
def exam_2(*values):
    sum = 0
    for i in values:
        print(i,end="\t")
        if i > 0:
            sum += i
    return sum

in_num = [random.randint(-10, 10) for _ in range(5)]


print("합계 :", exam_2(*in_num))

line_print()

# 문제3
def exam_3(*values):
    for i in values:
        if i >= 90:
            print(i,"은(는) A학점입니다.")
        elif i >= 80:
            print(i,"은(는) B학점입니다.")
        elif i >= 70:
            print(i,"은(는) C학점입니다.")
        elif i >= 60:
            print(i,"은(는) D학점입니다.")
        else:
            print(i,"은(는) F학점입니다.")

in_num2 = [random.randint(0, 100) for _ in range(5)]

exam_3(*in_num2)

line_print()


# 주급계산하기
# 이름, 근무시간, 시간당금액 주급 구하기


# def week_pay(w_name, w_time, w_pay):
#     w_week = (w_time * w_pay) * 5

#     print("주급 계산")
#     print("- 이름 :", w_name)
#     print("- 근무시간(1일 기준) :", w_time)
#     print("- 시간당 금액 :", w_pay)

#     print("= 총 주급 : ", format(w_week, ','), "원")   

# def i_info():
#     i_name = input("이름을 입력하세요 : ")
#     i_time = int(input("근무시간을 입력하세요 : "))
#     i_pay = int(input("시간당 금액을 입력하세요 : "))

#     week_pay(i_name, i_time, i_pay)

# i_info()



mydic = {}

def w_input():
    i_name = input("이름을 입력하세요 : ")
    i_time = int(input("근무시간을 입력하세요 : "))
    i_pay = int(input("시간당 금액을 입력하세요 : "))
    mydic["p_name"] = i_name
    mydic["p_time"] = i_time
    mydic["p_pay"] = i_pay

    w_process()

def w_process():
    mydic["w_total"] = (mydic["p_time"] * mydic["p_pay"]) * 5

    w_print()

def w_print():
    print(f"{mydic["p_name"]}의 주급은 {format(mydic["w_total"], ",")}입니다.")

w_input()