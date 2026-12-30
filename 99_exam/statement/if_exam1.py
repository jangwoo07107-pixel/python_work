# 숫자를 입력 받아 짝수와 홀수를 출력할 수 있도록 작업하기

num1 = int(input("숫자를 입력해 주세요 : "))
name = input("성명을 입력해 주세요 : ")

print("입력 값 : ", name, '-', num1)
print("입력 값 : %s - %d" % (name, num1))       #포맷스트링
print("입력 값 : {} - {}".format(name, num1))   #포맷매소드
print(f"입력 값 : {name} - {num1}")             #f-string



# 입력값 : 성명 - 숫자

if num1 % 2 == 0:
    print(f"{name}이 입력한 {num1}은(는) 짝수입니다.")
    if num1 > 90:
        print("90보다 크다")
    else:
        print("90보다 작다")
else:
    print(f"{name}이 입력한 {num1}은(는) 홀수입니다.")