'''
1. python programming 문자열을 거꾸로 출력될 수 있는 작성
[출력형식]
python programming > gnimmargorp nohtyp 출력
'''


my_list = "python programming"

my_len = len(my_list)

# print(my_len)
# print(my_list[0])

for i in range(my_len-1,-1,-1):
    # print(i,end="")
    # print("")
    print(my_list[i],end=" ")