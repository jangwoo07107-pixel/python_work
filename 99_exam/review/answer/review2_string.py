# [정답] 복습 2 - 문자열
s = "Python Programming"

# 문제 1
print(s.upper())
print(s.lower())

# 문제 2
print(s.swapcase())

# 문제 3
print(s.count('m'))             # 소문자 m 만 센다 (Programming 의 mm) -> 2

# 문제 4
print(s.find('P'))              # 0
print(s.rfind('P'))             # 7

# 문제 5
print(s[0:6])                   # Python  (0번 ~ 5번)
print(s[7:])                    # Programming (7번 ~ 끝)

# 문제 6
print(s[::-1])

# 문제 7
print(s.replace("Programming", "World"))

# 문제 8
print("12345".isdigit())        # True
print("abc123".isdigit())       # False
