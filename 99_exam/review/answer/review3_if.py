# [정답] 복습 3 - 조건문

# 문제 1
n = int(input("정수 입력: "))
if n > 0:
    print("양수")
elif n < 0:
    print("음수")
else:
    print("0")

# 문제 2
age = int(input("나이 입력: "))
if age < 7:
    print("유아")
elif age <= 12:
    print("어린이")
elif age <= 19:
    print("청소년")
else:
    print("성인")

# 문제 3
a = int(input("첫 번째 수: "))
b = int(input("두 번째 수: "))
if a > b:
    print("더 큰 수:", a)
elif a < b:
    print("더 큰 수:", b)
else:
    print("두 수가 같습니다")

# 문제 4
score = int(input("점수 입력: "))
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

# 문제 5
n = int(input("정수 입력: "))
if n % 3 == 0:
    print("3의 배수입니다")
else:
    print("3의 배수가 아닙니다")

# 문제 6
user_id = input("아이디: ")
user_pw = input("비밀번호: ")
if user_id == "admin" and user_pw == "1234":
    print("로그인 성공")
else:
    print("로그인 실패")

# 문제 7
year = int(input("연도 입력: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("윤년")
else:
    print("평년")
