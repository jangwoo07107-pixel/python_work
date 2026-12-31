# 라인 구분 줄 출력하기
def line_print():
    print("")
    print("*"*50)
    print("")


# 함수1
def basic_3():
    print("함수")
    print("함수")
    print("함수")

basic_3()


line_print()


# 리턴 값 함수 : 함수안에 함수를 호출 시에는 return이 있어야 함
def basic_4():
    return "함수"

print(basic_4())


line_print()


# 기본 매개변수 함수
def basic_5(n, str):
    for i in range(n):
        print(str)

# n = int(input("반복할 갯수와 문자를 입력하세요. "))
# str = input("출력할 문구를 입력하세요. ")

# print(n, "\t", str)
# basic_5(n, str)


line_print()


# 매개변수 함수 1
def line_pr2(linecount, count):
    for i in range(0, linecount):
        print("-" * count)

line_pr2(2,35)


line_print()


# 가변 매개변수 : 기본 매개변수는 호출 매개변수와 함수 매개변수가 동일해야하나 가변 매개변수는 호출 함수에 여러개를 입력할 수 있음.
def print_test2(n, *values):
    for i in range(n):
        for j in values:
            print(j)
        print()

print_test2(2, "asdfasdf", "프린터", "23123", "매개변수", "함수호출", "프린터2")


line_print()


# 매개변수에 수식을 지정할 수도 있음
def print_test5(n, m=2*3):
    for i in range(n):
        print("*" * m)



def myadd(*values):
    # print(type(values))
    sum = 0
    for i in values:
        print(i)
        sum += i

    return sum

print(myadd(1,2,3))

'''
매개변수는 함수외부로부터 내부로 값을 전달하기 위한 목적의 변수이다.
그러면 함수의 내부로부터 외부로 값을 보내려면 return 구문을 사용한다.
return은 값을 보내기도 하고 함수를 종료

함수에서 return 값을 보내면 호출 함수에 바로 출력되거나 보이지 않는다
print() 등을 사용하여야 확인 가능
'''