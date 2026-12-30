# exam1.py를 수정해서 작업하세요.
# 국어 = ____ 이런 형식으로
# 국어, 수학, 영어, 총점, 평균을 모두 출력하기
# 형식 1) %d 와 같은 포맷문자열로 출력 : 소수 2자리까지
# 형식 2) format이용해서 출력하기
# 형식 3) f string을 이용해서 출력하기


kor = 80
eng = 70
mat = 60
# kor, eng, mat = 80, 70, 60       여러 개 값을 한 줄에 할당

score = kor + eng + mat     # 과목 총점
avg = score // 3        # 과목 평균

print("형식1 --------------")
print("국어 : %d, 영어 : %d, 수학 : %d, / 총점 : %d, 평균 : %.2f" % (kor, eng, mat, score, avg))

print("형식2 --------------")
print("국어 : {}, 영어 : {}, 수학 : {}, / 총점 : {}, 평균 : {}".format(kor, eng, mat, score, avg))

print("형식3 --------------")
print(f"국어 : {kor}, 영어 : {eng}, 수학 : {mat}, / 총점 : {score}, 평균 : {avg}")
