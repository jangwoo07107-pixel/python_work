# 파이선에서 표준 입력과 출력

# 표준입력
num1 = int(input("숫자1:"))
num2 = int(input("숫자2:"))

result1 = num1 + num2            # 문자인 경우 + 연결 연산자로 출력
# result2 = int(num1) + int(num2)  # 숫자 연산을 원할 경우 정수 int()변환 출력

# print("문자출력 : ", result1)
# print("숫자출력 : ", result2)


# 표준출력 print
print(num1, num2)


# print로 출력되는 값과 값 사이에 구분 문자열을 주고 싶은 경우
print(num1, num2, sep=", ")


# end 매개변수에 값을 주면 출력이 완료되고 end 매개변수에 지정한 값이 자동으로 추가
# end 매개변수의 기본값은 /n
print(num1, num2, end=" / ")
print(num1, num2)