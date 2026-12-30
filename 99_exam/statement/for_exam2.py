# A ~ Z 까지 출력
# 문자열함수를 이용해서 작업하기
# [출력형식]
# ABCD ~ Z


# 불필요한 변수 선언으로 길어진 소스코드
# alphabats = "A"
# alphabate = "Z"
# a_start = ord(alphabats)
# a_end = ord(alphabate)
# for alpha in range(a_start, a_end+1):
#     print(chr(alpha),end="")
# print("")


alpha = ""

for code in range(ord("A"),ord("Z")+1):
    alpha += chr(code)

print(alpha,"\t",alpha)