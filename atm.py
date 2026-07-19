print("welcome to the HBL bank!")
balance=25000
print("1.balance \n 2.deposit \n 3.withdraw \n 4.exit")
choice=int(input("enter the choice:"))
if choice==1:
    print("your balance is", balance)
elif choice==2:
    amount=int(input("enter the amount to deposit"))
    amount+=balance
    print("the current balance is",balance)
elif choice==3:
    amount=int(input("enter the amount to withdraw here:"))
    amount==balance
    print("the current amount is",balance)
elif choice==4:
    print("Thankyou")
else:
    print("invalid")