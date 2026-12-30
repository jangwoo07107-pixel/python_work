# 문자열 검색 관련 함수 : count, idex, find

str1 = "Python P"
result = str1.count("P")       # 조건에 맞는 갯 수 출력
print(result, "개의 문자가 반복 출력")

# find : 문자열에서 찾는 문자가 있으면 index 를 반환
print(str1.find("y"), "번 위치")
print(str1.rfind("y"), "번 위치")
print(str1.index("y"), "번 위치")

# 찾는 문자열이 없는 경우
print(str1.find("j"), "번 위치")    # -1 리턴
# print(str1.index("j"), "번 위치")   # index를 사용하여 찾는 문자가 없으면 error 발생

# 해당 문자열로 시작하거나 종료하는 경우 True/False를 리턴
print(str1.startswith("Py"))
print(str1.endswith("Py"))
