"""same class different output
overloading = same method but different output"""
# class Animal:
#     def sound (self):
#         print("Animal sound ")
# class cat:
#     def sound(self):
#         print("Meow")
# class dog :
#     def sound(self):
#         print("bark")
# obj1=Animal()
# obj2=cat()
# obj3=dog()
# obj1.sound()
# obj2.sound()
# obj3.sound()
#OVERRIDING
# class Parent:
#     def DisplayName(self):
#         print("hello from parent")
# class Child:
#     def DisplayName(self):
#         print("hello from child")
# obj=Child()
# obj.DisplayName()
class Vehicle():
    def drive(self):
        print("Vehicle drive")
    pass
class Car():
    def drive(self):
        print("car drive")
def Startdrive(obj):
    obj.drive()
v=Vehicle()
c=Car()
# v.drive()
# c.drive()
Startdrive(v)
Startdrive(c)