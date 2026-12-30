# [정답] 복습 1 - 파이썬 기초
# 정답은 하나가 아닙니다. 결과가 같으면 다른 방식도 정답입니다.

# 문제 1
name = "홍길동"
age = 20
print("제 이름은", name, "이고, 나이는", age, "살입니다.")   # print의 , 사용 (공백이 자동으로 들어감)
print("제 이름은 %s이고, 나이는 %d살입니다." % (name, age))
print("제 이름은 {}이고, 나이는 {}살입니다.".format(name, age))
print(f"제 이름은 {name}이고, 나이는 {age}살입니다.")

# 문제 2
a = 17
b = 5
print("더하기:", a + b)
print("빼기:", a - b)
print("곱하기:", a * b)
print("나누기:", a / b)
print("몫:", a // b)
print("나머지:", a % b)
print("제곱:", a ** b)

# 문제 3
r = int(input("반지름 입력: "))
print(f"반지름 {r} 인 원의 넓이: {r * r * 3.14}")

# 문제 4
price = int(input("가격 입력: "))
count = int(input("개수 입력: "))
print(f"가격 {price}원 x {count}개 = {price * count}원")

# 문제 5
x = 10
y = 3
x, y = y, x          # 파이썬은 이렇게 한 줄로 교환 가능
print(f"x = {x}, y = {y}")

# (다른 방법) 임시 변수 사용
# temp = x
# x = y
# y = temp
