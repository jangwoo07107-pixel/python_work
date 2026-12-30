# 문자열의 타입을 체크하는 함수 : isXXXXX

str1 = "12345"
str2 = "12345ffddds"
str3 = "test"
str4 = "테스트"
str5 = "test123"
str6 = "TEST"


# is함수로 숫자, 문자, 숫자문자, 대문자, 소문자... boolen타입으로 구분
print(str1.isdigit())   # 숫자?
print(str2.isdigit())   # 숫자?
print(str1.isalpha())   # 문자?
print(str2.isdigit())   # 숫자?
print(str3.isalpha())   # 문자?
print(str4.isalpha())   # 문자?
print(str2.isalnum())   # 숫자문자?
print(str6.isupper())   # 대문자?
print(str6.islower())   # 소문자?
print(str6.isspace())   # 공백?
print("".isspace())