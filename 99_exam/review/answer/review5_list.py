# [정답] 복습 5 - 리스트 기초

# 문제 1
fruits = ["사과", "바나나", "포도", "딸기", "수박"]
print(fruits)

# 문제 2
print(fruits[0], fruits[2], fruits[-1])

# 문제 3
print(len(fruits))

# 문제 4
for f in fruits:                       # 방법 1
    print(f)
for i in range(len(fruits)):           # 방법 2
    print(fruits[i])

# 문제 5
scores = [85, 92, 78, 65, 99]
print("총합:", sum(scores), "/ 평균:", sum(scores) / len(scores))
print("최고점:", max(scores), "/ 최저점:", min(scores))

# (for 문으로 직접 구하기)
total = 0
high = scores[0]
low = scores[0]
for s in scores:
    total += s
    if s > high:
        high = s
    if s < low:
        low = s
print(total, total / len(scores), high, low)

# 문제 6
for s in scores:
    if s >= 80:
        print(s)

# 문제 7
chars = list("hello")
print(chars)
for i in range(len(chars) - 1, -1, -1):
    print(chars[i], end="")
print()

# 문제 8
nums = [0, 0, 0, 0, 0]
for i in range(5):
    nums[i] = int(input(f"{i + 1}번째 숫자: "))
print("합계:", sum(nums), "/ 평균:", sum(nums) / len(nums))
