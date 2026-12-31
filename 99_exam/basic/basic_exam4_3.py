# 1 ~ 1000까지 총합, 짝수의 합, 홀수의 합 구하기

my_list = list(range(1,1000))
list_count = len(my_list)

def list_sum(number):
    total = sum(number)
    total1 = sum(num 
        for num in number 
            if num % 2 == 1
        )
    total2 = sum(num 
        for num in number 
            if num % 2 == 0
        )

    print("- 1부터 1000까지 총합 :",total)
    print("- 1부터 1000까지 홀수의 합 :", total1)
    print("- 1부터 1000까지 짝수의 합 :", total2)

list_sum(my_list)
