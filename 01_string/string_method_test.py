# 문자열 관련 기본 기능

str1 = "Python P"
print(str1.upper())         # 대문자로
print(str1.lower())         # 소문자로
print(str1.swapcase())      # 대 > 소, 소 > 대문자로
print("test case".title())  # 단어 첫 글자가 대문자로

# 문자열변환 - replace는 원본을 변경하지 않고 변경된 또 다른 문자열을 생성 : 변수지정
str2 = str1.replace("Py","Sy")
print(str2)
print(str1)

# 메소드체이닝 : 메소드를 호출 결과를 이용해서 다시 메소드를 바로 호출할 수 있다.
str21 = str1.replace("Py","Sy").lower()
print(str21)


# str3을 데이터를 정제해서 공백과 특수문자\n을 지우고 출력해보기
str3 = "      data     da\nta     da\nta     "
print(str3)
result = str3.replace(" ","").replace("\n","")
print(result)


str4 = "           python            "
print(str4, len(str4))
print(str4.lstrip(), len(str4.lstrip()))
print(str4.rstrip(), len(str4.rstrip()))
print(str4.strip(), len(str4.strip()))