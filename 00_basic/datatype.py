# bool 데이터 타임을 확인

num1 = 1000
num2 = 4.5
mystr = "데이터"

# print(num1-mystr) 타입오류 예제 TypeError: unsupported operand type(s) for -: 'int' and 'str'

print(type(num1))
print(type(num2))
print(type(mystr))

print("\n")
# bool은 값을 True/False로 변환하는 내장함수, 0이 아닌 값이 존재하는 지
print("----------- True -------------")
print(bool(1==1))
print(bool(1))
print(bool(0))
print(bool("Error"))
print(bool(-1))
print(bool(10.5))
print(bool("test"))
print(bool([10,20]))
print("===="*5)
print(bool(0))
print(bool([]))
print(bool({}))
print(bool(()))
print(bool(None))