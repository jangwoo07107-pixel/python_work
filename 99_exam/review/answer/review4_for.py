# [정답] 복습 4 - 반복문

# 문제 1
for i in range(1, 11):
    print(i)

# 문제 2
total = 0
for i in range(1, 101):
    total += i
print("1부터 100까지의 합:", total)

# 문제 3
for i in range(2, 21, 2):          # 방법 1: 증가값 2
    print(i, end=" ")
print()
for i in range(1, 21):             # 방법 2: if 사용
    if i % 2 == 0:
        print(i, end=" ")
print()

# 문제 4
for i in range(10, 0, -1):
    print(i, end=" ")
print()

# 문제 5
dan = int(input("단 입력: "))
for i in range(1, 10):
    print(f"{dan} x {i} = {dan * i}")

# 문제 6
cnt = 0
total = 0
for i in range(1, 51):
    if i % 3 == 0:
        cnt += 1
        total += i
print("3의 배수 개수:", cnt, "/ 합:", total)     # 16개 / 408

# 문제 7
for i in range(1, 6):
    print("*" * i)

# (중첩 for 방법)
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()

# 문제 8
for i in range(1, 10):
    for dan in range(2, 10):
        print(f"{dan} x {i} = {dan * i:2d}", end="\t")
    print()
