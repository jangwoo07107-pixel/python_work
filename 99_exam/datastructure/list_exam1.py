# 88, 99, 77, 100, 99 를 저장할 수 있는 리스트를 생성하고
# 점수의 총합과 평균을 계산해서 출력
'''
[출력형식]
점수 총합 : 
평균 :
'''


score_list = [88, 99 ,77, 100, 99]

total = 0

for i in score_list:
    total += i

print("점수 총합 : ", total)
print("점수 평균 : ", int(total/len(score_list)))