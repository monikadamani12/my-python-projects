""" ATTRIBUTES = data, variables
1.CLASS ATTRIBUTES = comman for every object, define by object1, object2 (classname.attr)...
2. INSTANCE ATTRIBUTES = different for every objects , define by self.
"""
#DATA BASE OF SAME COLLAGE
# class Student():
#     collage_name="SPSC"     #same collage store 1 time in memory, COMMAN for every object
#     def __init__(self, name, marks):        #name, marks are diff for each stud so store many time in memory
#         self.name=name
#         self.marks=marks
# s1=Student("urmi", 92.2)
# print(s1.name, s1.marks)
# print(Student.collage_name)
""" if class attr and object attri has same name ,then the preference in object > than class"""
class Student():
    collage_name="SPSC"     
    name="sapna"        #this will not print b/c obj attr>class attr
    def __init__(self, name, marks):        
        self.name=name
        self.marks=marks
s1=Student("urmi", 92.2)
print(s1.name)
print(Student.collage_name)
