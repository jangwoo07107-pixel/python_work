# 모듈 사용하기
# 표준모듈의 종류확인 - 파이썬 설치하면 자동으로 포함되는 모듈
# -> help : 내장함수
# 
#       파이썬 설치하면 자동으로 사용할 수 있도록 제공되는 기본 함수

# help("modules")
'''
여러 줄 주석문 사용
[모듈]
- random은 파이썬에서 모듈이라고 부른다
- 외부 모듈의 기능을 쓰기 위해서 import해서 사용
- 모듈은 .py파일로 묶어놓은 코드 묶음
- import를 하면 모듈명이 변수처럼 사용할 수 있도록 내부에 등록
'''

import random

# start ~ end 까지에서 그 사이의 값이 랜덤하게 생성하여 num1에 지정, 단 end값은 end-1 값으로 정의
# 70 ~ 76 사이의 값을 랜덤하게 생성
num1 = random.randrange(70, 77)
print(num1)

# random.randrange(start, end(-1), step)
num2 = random.randrange(70, 77, 2)
print(num2)

# random.randint(start,end)  randint는 start와 end를 포함한 값 사이의 값을 출력
num3 = random.randint(70, 72)
print(num3)