# 순서가 있는 데이터구조 : list
# 파이썬은 같은 데이터 타임이 아니라도 하나의 리스트에 저장할 수 있다.


print(range(100))   # 범위에 대한 정보를 가지고 있는 객체

jumsu_list = [90, 84, 22, 39, 100]
subject_list = ["국어","영어","수학","과학","미술"]
my_list = [120,"국어"]

print(jumsu_list)
print(subject_list)
print(len(my_list)-1)     # 해당 리스트의 index 갯수를 구하는 함수 len()-1, 실제 리스트의 인덱스 갯수 표시 1 : 0부터 시작하기 때문


print("")

print(jumsu_list[0])    # 저장되어 있는 인덱스 갯수를 벗어나는 값을 입력하는 경우 indexerror 발생 : 예 jumsu_list[10]
print(subject_list)
print(my_list)

print("")

print("타입 : ",type(jumsu_list))
print(subject_list[3][1])


# 리스트에 저장된 모든 요소를 액세스

for i in jumsu_list:        # 리스트를 for 문을 실행하려면 변수에 index 의 순차적인 index의 값이 지정이 됨 
    print(i, end="\t")

print("")