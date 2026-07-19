import random
x= random.randint(50,90)
at=0
while(True):
    at+=1
    y=int(input("enter no here: "))
    if y>x:
        print("y is greater than x")
    elif y<x:
        print("y is less than x")
    else:
        print("invalid")