# 문자열 작성하기

str1 = ""
str2 = ''
str3 = '''
       python
       programming
       '''
str4 = """
       python
       programming
       """

print(str1, type(str1))
print(str2, type(str2))
print(str3, type(str3))
print(str4, type(str4))


# 문자열에서 +(연결), *(반복) 연산자 활용
str5 = "python programming"
str6 = "재밌다"

print(str5 + str6 +  str(100))
print((str5 + '\n') * 3)

# 문자열을 구성하는 문자들은 내부에 숫자로 변환이 가능하다. - ASCII
str7 = "a"
str8 = "A"
print(str7)
print(str8)

# 문자열 함수
# ord함수 : 문자 > ASCII로 변황
print(ord(str7))
print(ord(str8))
# chr함수 : ASCII > 문자로 변환 (ASCII 값에 해당하는 문자로 변환)
print(chr(ord(str7)))
print(chr(ord(str8)))
print(chr(ord(str8)+3))

# 문자열 내부에 특수문자를 처리하는 경우
print("방탄소년단 '제이홉'")
print('방탄소년단 "제이홈"')
print("방탄소년단 \"제이홉\"")