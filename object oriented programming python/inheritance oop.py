
# class Super_class():
#     name="parent"
#     def showName(self):
#         print(f"i am {self.name}class")
# class Sub_class(Super_class):
#     Super_class.name="child"
#     def showName(self):
#         print(f"i am {self.name}class")
# s1=Sub_class()
# s1.showName()
# s=s1.showName
# print(s1.name)
# s2=Sub_class("monika")
# s2.showName()
# print(s2)
# class Employee:
#    def __init__(self, name , id):
#        self.name = name
#        self.id = id
#    def ShowDetails(self):
#         print(f"the employee name :{self.name}and id :{self.id}")
# class programmer(Employee):
#     def showLanguage(self):
#         print("the default language is python")
# e1=Employee("rohan das", 444)
# p1=programmer("harry",122)
# p1.showLanguage()
# e1.ShowDetails()
class Laptop:
    def turnOn(self):
        print("laptop on")
class Mobile:
    def turnOn(self):
        print("mobile on")
class Fan:
    def turnOn(self):
        print("Fan on")
l1=Laptop()
m1=Mobile()
f1=Fan()
l1.turnOn()
m1.turnOn()
f1.turnOn()



       
      