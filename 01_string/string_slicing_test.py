# 문자열의 인덱싱과 슬라이싱 기능

str1 = "python programming"
print(str1)

# 문자열은 내부적으로 index 를 가지고 있다.
print(str1[0])
print("문자열의 길이 :",len(str1))

# 마지막 문자열 출력
print(f"마지막 문자 : {str1[len(str1)-1]}")
print(f"마지막 문자 : {str1[5]}")
print(str1[0:3]+str1[5:10])

print(str1[-1])

# 문자열 슬라이싱
print(str1[0:5])
print(str1[:8])
print(str1[8:])
print(str1[:])