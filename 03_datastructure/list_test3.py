# 리스트 사용할 수 있는 기능

list1 = list(range(1,20,2))
print(list1)

print("")


# reversed() 함수를 이용하면 생성된 리스트 값을 역순으로 변환
list2 = list(reversed(range(1,20,2)))
print(list2)

print("")


# 리스트에 요소를 추가하기
# append 메소드를 이용해서 요소를 리스트에 추가할 수 있다. 맨 뒤쪽 자리
list1.append(21)
print(list1)

print("")

# list1을 통해서 액세스할 수 있는 리스트의 2번 요소(3번째 요소)
list1[2] = 50
print(list1)

print("")

# reverse() 를 이용해서 리스트의 요소를 역순으로 뒤집기
subject_list = [88, 99, 77, 100, 99]
print(subject_list)

print("")

subject_list.reverse()
print(subject_list)

print("")

# sort 를 사용하여 정렬
subject_list.sort()
print(subject_list) # 오름차순 정렬
subject_list.sort(reverse=True)
print(subject_list) # 내름차순 정렬

print("")

# insert 메소드를 위치를 지정하여 추가하기
subject_list.insert(1, 55) # 인덱스 1번 자리에 추가하고 이전 1번은 한 칸씩 밀려남 2, 3, 4 ~
print(subject_list)

print("")

# remove 를 사용하면 리스트에 있는 동일한 요소를 모두 찾아 삭제
subject_list.remove(99)
print(subject_list)

print("")

# pop 을 이용해서 맨 뒤의 값을 꺼내기
# pop 은 호출 후에 꺼낸 요소의 값을 리턴
# pop 은 뒤에서 부터 삭제
value1 = subject_list.pop()
value2 = subject_list.pop()
print(subject_list)
print("pop1 : ",value1)
print("pop2 : ",value2)