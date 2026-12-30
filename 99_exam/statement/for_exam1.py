# 구구단을 입력 받아서 입력 받은 단을 출력
# [출력형식]
# 9 * 1 = 9  ~ 9 * 9 = 81


gugudan = int(input("구구단 출력할 단을 입력하세요 : "))

print("="*30)

if gugudan < 1 or gugudan > 9:
    print("잘 못 된 단입니다.")
else:
    print(f"{gugudan} 단")
    print("*"*30)
    for i in range(1,10):
        sum = i * gugudan
        print(f"{gugudan} * {i} * = {sum}","\t",end="")