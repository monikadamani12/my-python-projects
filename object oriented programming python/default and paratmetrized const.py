#DEFAULT CONSTRUCTOR
# class Student:
#     def __init__(self): 
#         pass
#PARAMETERIZED CONSTRUCTOR
class Student:
    def __init__(self,name, marks ):
        print("add new student in database.")
        self.name=name
        self.marks=marks
std1=Student("zainab",95.5)
print(std1.name, std1.marks)
std2=Student("sapna",90)
print(std2.name,std2.marks)
