""" _ _init_ _ function also called constructor 
all classes have function called __init__(), which is executed when class being initiated and
object being craeted or executed
object=Classname(): these parenthesis use to call the contructor
constructor always take an argument / parameter= self
Self = is a refrence of current object of class, and use to access variables that belong to class
self = object that we create
data or variables that stores in object and class are called ATTRIBUTES
CREATING CLASS:
Class Classname:
    def __init__(self,fullname)
    self.name=fullname          #self means s1
CREATING OBJECT:
S1=Classname("monika")
print(s1.name)
all stored data for object called ATTRIBUTE"""

# class Student:
#     name="monika"
#     def __init__(self):     #SAME AS std=student() that oject
#         print("addd new student in database.")
# std1=Student()
class Student:
    def __init__(self, fullname, age):
        self.name=fullname
        self.age=age
s1 = Student("bhawna",18)

print(s1.name)
print(s1.age)
s2=Student("monika", 20)
print(s2.name,s2.age)