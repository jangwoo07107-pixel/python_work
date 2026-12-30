# 국어, 영어, 수학 점수를 임의로 지정하고 (값은 임의로 정의)
# 총점과 평균을 계산해서 출력하기
# [출력형태]
# 총점 : _______
# 평균 : _______


kor = 80
eng = 70
mat = 60
# kor, eng, mat = 80, 70, 60       여러 개 값을 한 줄에 할당

score = kor + eng + mat     # 과목 총점
average = score // 3        # 과목 평균

print("국어, 영어, 수학")
print("총점 : ", score)
print("평균 : ", average)

print(f"국어/영어/수학 총점 : {score}, 평균 : {average}")


print("-"*30)
print("\n")


scores = {"국어":95, "영어":80, "수학":85}
total = 0

for subject, score2 in scores.items():
    print(f"{subject} : {score2} 점")
    total =+ score

average2 = total // len(scores)

print("="*30)
print(f"- 총점 : {total} 점")
print(f"- 평균 : {average2} 점")