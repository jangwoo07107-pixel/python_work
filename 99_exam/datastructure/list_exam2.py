'''
1. python programming 문자열을 거꾸로 출력될 수 있는 작성
[출력형식]
python programming > gnimmargorp nohtyp 출력

2. python programming 문자열을 리스트로 변환하고
1) python programming 출력하기
2) gnimmargorp nohtyp 출력하기

1)번과 2)번을 각각의 for문으로 처리하기
'''


my_list = "python programming"

my_len = len(my_list)

# print(my_len)
# print(my_list[0])

for i in range(my_len-1,-1,-1):
    # print(i,end="")
    # print("")
    print(my_list[i],end="")


print("")
print("-"*50)

my_list2 = list(my_list)

# print(len(my_list2))

for i in range(0, len(my_list2)):
    # print(i, end="")
    print(my_list2[i], end="")

print("")

for j in range(len(my_list2)-1, -1, -1):
    # print(j, end="")
    print(my_list2[j], end="")

print("")