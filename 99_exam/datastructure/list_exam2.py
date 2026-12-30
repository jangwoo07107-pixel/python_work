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
'''
코드 간소화 : 문자열을 리스트로 변환하면 문자열이 각각 분리가 되어 리스트에 저장,
일반적으로 for문 사용 시 range 를 리스트 변수로 간소화 할 수 있음
for h in my_list2:    
    print(h, end="")
'''

print("")

for j in range(len(my_list2)-1, -1, -1):
    # print(j, end="")
    print(my_list2[j], end="")

print("")
print("-"*100)


# my_list2 = list(my_list)

for h in my_list2:    
    print(h, end="")

print("")

revers_list = ""

for k in range(len(my_list2)-1,-1, -1):
    print(my_list2[k], end="")
    revers_list += my_list2[k]

print("\n\n")

print(revers_list)

for m in range(len(revers_list)-1, -1, -1):
    print(revers_list[m], end="")
print("")