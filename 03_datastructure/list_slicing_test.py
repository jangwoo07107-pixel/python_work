# 리스트도 슬라이싱을 지원

# my_list = [1, 2, 3, 4, 5, 6, 7]
my_list = list(range(0, 101, 10))

print(my_list)

print(my_list[2])

# 슬라이싱 : 원하는 부분만 추출(n, m-1)
print(my_list[2:4])     # index 2부터 3까지(0부터이니까 값이 4 이면 4번째 인덱스인 index 3번이 됨)
print(my_list[:5])      # 0부터 index 4까지
print(my_list[5:])      # index 4부터 끝까지
print(my_list[1:5:2])   # n번에서 m-1까지 요소 중 2step 의 값
print(my_list[:])       # 전체
print(my_list[::2])     # 양수 : 0번부터 2step 씩 뒤로
print(my_list[::-2])    # 음수 : 끝에서부터 2step 씩 앞으로