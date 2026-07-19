num=int(input("enter the number:"))
if num>1:
    for i in range(2,num ):
        print("P")
        if num%i==0:
            print("not prime number")
            break
        else:
            print("prime number")
    