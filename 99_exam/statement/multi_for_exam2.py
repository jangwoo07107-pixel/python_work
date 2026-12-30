

for i in range(1,6):
    if i == 3:
        h = 5
    else:
        h = 6
    for j in range(1,h):
        print("2"," ",end="")
        if i == 3 and j == 2:
            print("너", "", end="")
    print("")
print("")




for i in range(1,6):    
    for j in range(1,6):
        if i == 3 and j ==3:
            print("너\t", end="")
        else:
            print("*\t", end="")
    print("")
print("")