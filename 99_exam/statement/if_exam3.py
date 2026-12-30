# score를 입력 받아 다음과 같이 평가해서 출력하세요

# score점수의 값이 90 ~ 100 : A학점
# score점수의 값이 80 ~  89 : B학점
# score점수의 값이 79 ~  79 : C학점
# score점수의 값이 60 ~  69 : D학점
# score점수의 값이 0 ~   59 : F학점

# [출력형식]
# 점수: 99 - A학점

# 과 같이 출력하기

score = int(input("점수를 입력 : "))

print("-"*40)

def scoreGrade():
    if score >= 90:
        print(f"점수 : {score} - A 학점")
    elif score >= 80:
        print(f"점수 : {score} - B 학점")
    elif score >= 70:
        print(f"점수 : {score} - C 학점")
    elif score >= 60:
        print(f"점수 : {score} - D 학점")
    else:
        print(f"점수 : {score} - F 학점")
    

if score < 0 or score > 100:
    score = int(input("잘 못 된 점수, 다시 입력 : "))
    scoreGrade()
else:
    scoreGrade()