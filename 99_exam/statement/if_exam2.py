#  두 사람이 주사위를 던져 더 큰 수가 나오면 이기도록 작업
#  A가 이기거나 B가 이기거나 비기는 결과가 출력될 수 있도록 작업하기
 
#  [출력형식]
#  A의 주사위:____
#  B의 주사위:____

#  A가 이겼습니다.(B가 이겼습니다. or 둘이 동일합니다.)


import random

people1 = random.randrange(1, 7)
people2 = random.randrange(1, 7)

# people1 = int(input("A의 주사위 입력 : "))
# people2 = int(input("B의 주사위 입력 : "))

print(f"A의 주사위 : {people1}")
print(f"B의 주사위 : {people2}")

if people1 > people2:
    print("A 주사위가 이겼습니다.")
elif people1 < people2:
    print("B 주사위가 이겼습니다.")
else:
    print("A와 B가 동일합니다.")