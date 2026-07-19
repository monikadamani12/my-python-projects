""" CLASS is collection of two things:
1.ATTRIBUTES = data , variables OR Properties of class
2.METHODS = are functions that belongs to object
"""
#CREATING CLASS USING METHOD
class Student:
    def __init__(self,name, marks ):
        self.name=name
        self.marks=marks
    def welcome(self):
        print("welcome student")
s1=Student()
s1.welcome()