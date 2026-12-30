# 구구단 출력하기
# [출력형태]
# 2 * 1 = 2   (탭) ~ 2 * 9 = 18
# 3
# 9 * 1 = 9 (탭) ~ 9 * 9 = 81


# 가로방향
print("="*140)
for dan in range(2,10):
    print(dan,"단)")
    for j in range(1, 10):
        # print(f"{dan} * {j} * = {dan*j}","\t",end="")
        print("%d * %d = %d\t" % (dan, j, dan*j), end="")
    print("")
    if dan < 9:
        print("-"*140)
print("="*140)



print("\n\n")


# 세로방향 연습

# 단 타이틀
print("="*125,end="\n")
for dan in range(2,10):
    print(f"{dan} 단","\t\t",end="")
print("")
print("-"*125,end="\n")

# 단별 구구단
for dan in range(1,10):
    for j in range(2, 10):
        print(f"{j} * {dan} * = {dan*j}","\t",end="")
    print("")
print("="*125)