'''
1번부터 9번까지 모든 항목은 구현을 하신 후 결과를 출력할 수 있도록 작업하세요
1. 다음과 같은 데이터를 이용하여 리스트를 작성하세요.
studentlist = 장동건, 김법룡, 장기용, 이민호, RM, 정국, 지민, 홉
2. 위의 리스트에 데이터를 마지막에 추가합니다.
슈가, 진, 뷔
3. 홉의 이름을 제이홉으로 변경하기
4. studentlist 리스트에 저장된 모든 학생을 앞에서부터, 뒤에서부터 각각 출력하기(슬라이싱이용)
5. studentlist 리스트를 내림차순으로 정렬한 후 3번 요소부터 모든요소를 슬라이싱하기
6. 정우성을 장기용 오른쪽에 추가하세요.
7. 슈가와 제이홉의 점수를 추가하세요. (슈가와 제이홉이 저장된 요소에 수정되어 추가되는 것이므로 슈가값과 제이홉의 값은 지워집니다.)
슈가 : [100, 90, 80]
홉 : [88, 77]
8. 슈가의 2번 요소의 점수를 100으로 변경하세요.
9. 슈가의 모든 점수를 슬라이싱을 이용해서 출력하세요.(슈가의 점수만 출력합니다.)
'''

studentlist = ["장동건", "김법룡", "장기용", "이민호", "RM", "정국", "지민", "제이홉"]
print("1.번", studentlist)

print("")
print("*"*50)
print("")

my_list1 = ['슈가','진','뷔']
studentlist.extend(my_list1)
print("2.번", studentlist)

print("")
print("*"*50)
print("")

# print(studentlist.index("제이홉"))
studentlist[studentlist.index("제이홉")] = "홉"
print("3.번", studentlist)

print("")
print("*"*50)
print("")


print("4-1.번", studentlist[::1])
print("4-2.번", studentlist[::-1])

print("")
print("*"*50)
print("")

studentlist.sort()
# print(studentlist)
print("5번.", studentlist[3:])

print("")
print("*"*50)
print("")

# print(studentlist.index("장기용"))
studentlist.insert(5,"정우성")
print("6.번", studentlist)

print("")
print("*"*50)
print("")

su_idx = studentlist.index("슈가")
# print(su_idx)
hop_idx = studentlist.index("홉")
# print(hop_idx)

studentlist[3] = [100, 90, 80]
studentlist[11] = [88, 77]
print("7.번", studentlist)

print("")
print("*"*50)
print("")

# print(studentlist.index([100, 90, 80]))
studentlist[3][1] = 100
print("8.번", studentlist)

print("")
print("*"*50)
print("")

# print(studentlist[3])
print("9.번 ", end="")
for i in studentlist[3]:
    print(i, end=" ")