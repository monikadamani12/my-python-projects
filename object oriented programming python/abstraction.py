"""hiding unnecessary feature , showing important feature only
or hiding the implimentation details of class and only showing essential feature of user
creating class where you define what should be done but not how to done"""
# class Car: 
#     def __init__(self):
#         self.acc= False
#         self.brk=False
#         self.clutch=False
#     def carstart(self):         #METHOD
#         self.acc= True
#         self.brk=True
#         self.clutch=True
#         print("car started")
# car1=Car()
# car1.carstart()

# class FoodApp():
#     # @abstractmethod
#     def place_order(self, item):
#         pass
# class Zomato(FoodApp):
#     def place_order(self, item):
#         print(f"Zomato : ordering {item} from nearby restaurant")
# class Swiggy(FoodApp):
#     def place_order(self, item):
#         print(f"Siggy : ordering {item} with 30 min delivery")
# app= Zomato()
# app.place_order("Pizza")
# from abc import ABC, abstractmethod
# class A(ABC):
#     @abstractmethod
#     def anyMethod(self):
#         pass
# class B(A):
#         def anyMethod(self):
#                print("hello from anymethod")


#         def myMethod(self):
#             print("Hello from MyMethod")  
# obj=B() 
# obj.myMethod()
# obj.anyMethod()


# from abc import ABC, abstractmethod
# class Vehicle(ABC):
#     def __init__(self,brand,type):
#         self.brand=brand
#         self.type=type
#     @abstractmethod
#     def startengine(self):
#         pass
#     def showInfo(self):
#         print(f"brand = {self.brand} and type = {self.type}")
# class car(Vehicle):
#     def startengine(self):
#         print("car starts")
#     def maxspeed(self):
#         print("max speed is 150km/hr")
# class Bike(Vehicle):
#     def startengine(self):
#         print("bike starts")
#     def maxspeed(self):
#         print("max speed is 80km/hr")
# obj=car("swift","Auto")
# obj.showInfo()
# obj.startengine()               
# obj.maxspeed()
# obj2=Bike("Metro","Electrical")
# obj2.showInfo()
# obj2.startengine
# obj2.maxspeed()
#BANK PROGRAM
from abc import ABC, abstractmethod
class Bank(ABC):
    def __init__(self, username, password, acount, balance=50000):
        self.username=username
        self.password=password
        self.account=acount
        self.balance=balance
    @abstractmethod
    def withdraw(self):
        pass
    @abstractmethod
    def deposite(self):
        pass
class Saving(Bank):
    def withdraw(self):
        #self.amount=amount
        amount=int(input("enter the amount you want to withdraw here"))
        password=int(input("enter ur password here..."))
        if password==12345:
            if amount< self.balance:
                self.balance-=amount
                print(f"your current balance is {self.balance}")
            else:
                ("u dont have that much balance")
        else:
            ("incorrect pasword")
    def deposite(self):
        amount=int(input("enter amount your want to deposite here.."))
        password=int(input("enter password here"))
        password==12345
        self.balance+=amount
        print (f"your current balance {self.balance}")
obj=Saving(username="monika", acount="saving", balance=50000, password=12345)
obj.withdraw()
obj.deposite()
class Current(Bank):
    def withdraw(self):
        amount=int(input("enter the amount you want to withdraw here"))
        password=int(input("enter ur password here..."))
        if password==12345:
            if amount< self.balance:
                self.balance-=amount
                print(f"your current balance is {self.balance}")
            else:
                ("u dont have that much balance")
        else:
            ("incorrect pasword")
    def deposite(self):
        amount=int(input("enter amount your want to deposite here.."))
        password=int(input("enter password here"))
        password==12345
        self.balance+=amount
        print (f"your current balance {self.balance}")
obj1=Current(username="monika", acount="saving", balance=50000, password=12345)
obj1.withdraw()
obj1.deposite()
