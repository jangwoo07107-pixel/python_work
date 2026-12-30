# exam1.py에서 국어, 영어, 수학을 표준입력을 이용해서 입력 받아 작업
# 단축키 : ctrl+shift+l 부분선택 후 문서 내 전체 변경

kor = input("국어 점수 입력(숫자만) : ")
eng = input("영어 점수 입력(숫자만) : ")
mat = input("수학 점수 입력(숫자만) : ")

score = 0
avg = 0

score = int(kor) +  int(eng) + int(mat)
avg = score // 3


print("--"*20)
print("입력받은 국어,영어,수학 점수 총점과 평균")
print("--"*20)
print(f"총점 : {score} 점")
print(f"평균 : {avg} 점")
print("=="*20)