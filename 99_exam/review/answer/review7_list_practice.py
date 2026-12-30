# [정답] 복습 7 - 리스트 메서드 · 슬라이싱 · 집계

# 문제 1
fruits = ["사과", "바나나", "포도"]
fruits.append("딸기")
print(fruits)
fruits.insert(1, "수박")
print(fruits)
fruits.extend(["귤", "키위"])
print(fruits)
fruits.remove("바나나")
print(fruits)
print(fruits.pop())
print(fruits)

# 문제 2
scores = [72, 95, 88, 60, 100, 85]
scores.sort()
print(scores)
scores.sort(reverse=True)
print(scores)
print(scores[:3])                  # [100, 95, 88]
print(scores[-2:])                 # [72, 60]
print("총점", sum(scores), "평균", sum(scores) / len(scores),
      "최고", max(scores), "최저", min(scores))

# 문제 3
numbers = list(range(1, 21))
print(numbers[:5])
print(numbers[-5:])
print(numbers[::2])                # 홀수
print(numbers[1::2])               # 짝수
print(numbers[::-1])
print(numbers[4:10])               # 5번째 ~ 10번째 요소 (인덱스 4 ~ 9)

# 문제 4
cart = ["우유", "빵", "계란"]
for item in ["빵", "치즈"]:
    if item in cart:
        print(item + "이(가) 있습니다")
    else:
        print(item + "이(가) 없습니다")

# 문제 5
lst = [3, 8, 1, 9, 4]
total = 0
for v in lst:
    total += v
print(total, total / len(lst))
print(total == sum(lst), total / len(lst) == sum(lst) / len(lst))

# 문제 6
names = ["철수", "영희", "민수", "지수"]
for i in range(len(names)):
    print(f"{i + 1}번: {names[i]}")
for n in names[::-1]:
    print(n)
names[names.index("민수")] = "민호"
print(names)

# 문제 7
nums = [5, 3, 8, 3, 9, 3, 1]
print("3의 개수:", nums.count(3))
while 3 in nums:                   # 3이 남아 있는 동안 계속 삭제
    nums.remove(3)
print(nums)
nums.sort()
print(nums)                        # [1, 5, 8, 9]
