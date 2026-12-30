'''
1. 리스트에 요소의 갯수를 입력 받고 각 요소에 저장될 값들을 입력받아 리스트를 작성하세요
  리스트의 요소를 몇 개 만들까요? 5
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
'''

my_list = []

in_num = int(input("리스트 요소를 몇 개 만들까요?    "))

total = 0

for i in range(in_num):
    in_value = input("리스트에 추가 될 값을 입력하세요. :   ")
    if in_value.isdigit() == True:
        my_list.append(int(in_value))
        total = total + my_list[i]
    else:
        my_list.append(in_value)

print(my_list)

# print(len(my_list))

print("")
print("*"*100)
print("")

# total = 0

# for j in my_list:
#     # print(j, end="\t")
#     if str(j).isdigit() == True:
#         total += j
#     else:
#         print("")

print("요소의 합 : ", total)
print("요소의 평균 : ", int(total/len(my_list)))

print("")
print("*"*100)
print("")