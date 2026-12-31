def line_print(linecount=1, count=10, mark='-'):
    for i in range(1, linecount+1):
        print(count * mark)

line_print()
line_print(5)
line_print(5, 30, "*")
line_print(mark='!')    # 지정해서 호출하기