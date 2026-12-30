# 연산자

num1 = 100
num2 = 3

# 산술연산자 +, -, *, /, %, //, **(제곱)
print("num1 ** num2 = ", (num1 ** num2))

print("\n")

# 비교연산자
print("num1 > num2 =", (num1 > num2))
print("num1 < num2 =", (num1 < num2))
print("num1 >= num2 =", (num1 >= num2))
print("num1 <= num2 =", (num1 <= num2))
print("num1 == num2 =", (num1 == num2))
print("num1 != num2 =", (num1 != num2))

print("\n")

# 논리연산자 and, or
num3 = 1000
num4 = 10

print(num3 > 10 and num3 >= 10)
print(num3 >= 10 or num3 > 10)
print(num3 <= 10 or num4 > 20)


if num1 >= 90 and num4>=100 :
    print("통과")
else :
    print("다시 시작")