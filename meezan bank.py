print("WELCOME MEEZAN BANK")
balance=30000
print("1. balance \n 2.deposite \n 3. withdraw \n 4.exit")
choice=int(input("enter the choice here: ")  )
if choice==1:
    print("ur balance is ", balance)
elif choice==2:
    amount=int(input("enter the amount you want to deposite  here: "))
    balance=balance+amount
    print(balance)
elif choice==3:
    amount=int(input("enter the amount you want to withdraw here: "))
    balance-=amount
    print(balance)
elif choice==4:
    print("Thankyou")
else:
    print("invalid ")