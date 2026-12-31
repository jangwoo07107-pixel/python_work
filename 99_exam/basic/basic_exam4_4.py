'''
1 ~ 10 사이 정수를 입력 받아 구구단 완성
2보다 작고 9보다 크면 "잘 못 된 숫자가 입력되었습니다." 메시지 출력
'''


def in_gugudan():
    gu_num = int(input("1보다 크고 10보다 작은 정수를 입력하세요. :"))

    for i in 9:
        print(f"{gu_num} * {i} = {gu_num*i}")


in_gugudan()