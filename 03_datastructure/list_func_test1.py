# 리스트, 튜플, 집합 ... 등 자료구조에서 여러 데이터가 저장된 자료구조에서 쓸 수 있느 함수
# 집계, 통계 관련 함수

my_list1 = [10, 20, 30, 40, 50]
my_list2 = [10, 20, 'a', 40, 50]

print("리스트의 길이 : ", len(my_list1))

print("리스트의 합 : ", sum(my_list1))      # 합계 리스트 숫자 형식만 가능
print("리스트에 저장된 요소의 최대값 : ", max(my_list1))
print("리스트의 저장된 요소의 최소값 : ", min(my_list1))


# in / not in 연산자
print(10 in my_list1) 
print(100 in my_list1)
print("*"*50)
print(10 not in my_list1)
print(100 not in my_list1) 