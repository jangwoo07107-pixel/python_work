# 라인 구분 줄 출력하기
def line_print():
    print("")
    print("*"*50)
    print("")


def elec(menu_in, charge):
    charge = 1
    if menu_in == 1:
        charge = 50 * charge
    elif menu_in == 2:
        charge = 45 * charge
    elif menu_in == 3:
        charge = 30 * charge
        

    print("- 사용자 코드 : ", menu_in)
    print("- 사용요금 :", charge, "원")
    print("- 부가세 :", charge*0.5, "원")
    print(f"= 총 수도 요금 : {charge+(charge*0.5)} 원")

menu_in = int(input("******* Menu *******\n1. 가정용 (liter당 50원)\n2. 상업용 (liter당 45원)\n3. 공업용 (liter당 30원)\n- 메뉴를 선택하세요 : "))
charge = int(input("- 사용량을 입력하세요 : "))

elec(menu_in, charge)