'''
1. 리스트에 요소의 갯수를 입력 받고 각 요소에 저장될 값들을 입력받아 리스트를 작성하세요
  리스트의 요소를 몇 개 만들까요? 5
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
  리스트에 추가될 값을 입력하세요:_____
'''

my_input = int(input("리스트의 요소를 몇 개 만들까요? "))

my_list = list(range(my_input))

for i in my_list:
    # print(i, end="\t")    
    my_list[i] = int(input("리스트에 추가 될 값을 입력하세요.  "))
    
print("입력 받은 리스트 : ", my_list)

print("")

for k in my_list:
    print(k, end="\t")

print("")

for m in range(len(my_list)-1,-1,-1):
    print(my_list[m], end="\t")

print("")


# my_list.reverse()
# print(my_list)

total = 0

for j in my_list:
    total += int(j)

# print(len(my_list))

print("요소의 합 : ", total)
print("요소의 평균 : ", int(total/len(my_list)))