class Room:
    def checkIn(self):
        date = input("Enter check-in date: ")
        print("Customer Checked In on:", date)
    def checkOut(self):
        day = input("Enter check-out day: ")
        print("Customer Checked Out on:", day)
        
class SweetRoom(Room):
    def __init__(self, Ac, Minibar, price=25000):
        self.price = price
        self.AC = Ac
        self.Minibar = Minibar
        print(f"Sweet Room setup \n Price: {self.price} \n AC: {self.AC} \n Minibar: {self.Minibar}")
class DoubleBed(Room):
    def __init__(self, Ac, Minibar, price=15000):
        self.price = price
        self.AC = Ac
        self.Minibar = Minibar
        print(f"Double Bed setup \n Price: {self.price} \n AC: {self.AC} \n Minibar: {self.Minibar}")
class SingleBed(Room):
    def __init__(self, Ac, Minibar, price=5000):
        self.price = price
        self.AC = Ac
        self.Minibar = Minibar
        print(f"Single Bed setup \n Price: {self.price} \n AC: {self.AC} \n Minibar: {self.Minibar}")
print("welcome to zainab resort ")
while True:
    print("we have that rooms 1. sweetroom \n 2. double \n 3. single")
    choice=int(input("enter the room no u want:"))
    
    if choice==1:
        s1 = SweetRoom(Ac=True, Minibar=True)
    elif choice == 2:
        d1 = DoubleBed(Ac=True, Minibar=False)
    elif choice == 3:
        sb1 = SingleBed(Ac=False, Minibar=False)
    if input("if u want checkin press i:")=="i":
        check=input("enter check in date :")
        checkout=int(input("enter the days heere  "))
        bill=sb1.price*checkout
        print(f" u check in at{check} \n u check out after {checkout} days \n ur total bill will be {bill}")
    else:
        print("invalid choice")
    if choice==1:
        s1 = SweetRoom(Ac=True, Minibar=True)
    elif choice == 2:
        d1 = DoubleBed(Ac=True, Minibar=False)
    elif choice == 3:
        sb1 = SingleBed(Ac=False, Minibar=False)
    if input("if u want checkin press i:")=="i":
        check=input("enter check in date :")
        checkout=int(input("enter the days heere  "))
        bill=d1.price*checkout
        print(f" u check in at{check} \n u check out after {checkout} days \n ur total bill will be {bill}")
    else:
        print("invalid choice")
    if choice==1:
        s1 = SweetRoom(Ac=True, Minibar=True)
    elif choice == 2:
        sb1 = DoubleBed(Ac=True, Minibar=False)
    elif choice == 3:
        d1 = SingleBed(Ac=False, Minibar=False)
    if input("if u want checkin press i:")=="i":
        check=input("enter check in date :")
        checkout=int(input("enter the days heere  "))
        bill=sb1.price*checkout
        print(f" u check in at{check} \n u check out after {checkout} days \n ur total bill will be {bill}")
    else:
        print("invalid choice")
    