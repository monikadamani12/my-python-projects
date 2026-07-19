"""list is built in datatype that store set of value , 
it can store diff type of element(int,float,string,boolean etc)
list is mutable or changable but string and tuple are immutable,
"""
# marks=[80,95.4, 45,88.9,93]
# print(marks)
# print(type(marks))      #type of marks
# print(marks[2])         # use of index
# print(len(marks))       #length of list
# student=["monika", "SE","3rdyear", 20,88.8]     # use of diff datatype
# print(student)
# print(type(student[0]) )
# student[0]="Bhawna"         #list item can be change
"""INDEXING"""
# list1=[1,2,3,"urmila",2.1]
# print(list1[0])         #returns particular element thats index is mention
"""NEGATIVE INDEXING"""
# list1=[1,2,3,"urmila",2.1]
# print(list1[-1])        #it return 2.1
"""ITERARTE THROUGH LIST"""
# list1=[1,2,3,"urmila",2.1]
# print(list1)   
# for i in list1:
#     print(i)   
"""CHECK  IF SPECIFIC ITEM EXIST IN LIST"""
# list1=[1,2,3,"zainaab",2.1]
# print(list1)
# if "urmila" in list1:
#     print("yes found")
# else:
#     print("not found")
"""EXTEND LIST BY ADDING ANOTHER LIST AT END"""
# list1=[1,2,4,5,6,43,11]
# print(list1)
# list2=["a","b","c","d"]
# list1.extend(list2)
# print("updated list", list1)

"""UPDATE THE LIST"""
# list1=[1,2,3,"urmila",2.1]
# print(list1)
# list1[2]="zainab"
# print("updated list:", list1)
"""delete the particular element in list"""
# list1=[1,2,3,"urmila",2.1]
# print(list1)
# del list1[3]            #it removes the urmila
# print("updated list", list1)
"""DELETE ENTIRE LIST"""
# list1=[11,2,3,4,56,7]
# print(list1)
# del(list1)
"""DELETE MULTIPLE ELEMENT"""
# list1=[1,2,3,"urmila",2.1]
# print(list1)
# del list1[1:4]      #remove 2,3,urmila
# print("updated list: ",list1)

"""SLICING IN LIST"""
# list_slice=[starting_index : ending_index]    ending index will not be included
# slice=[1,2,3,4,5,6,7]
# print(slice[1:5])
# print(slice[:5])        #same as [0:5]
# print(slice[1:])        #same as[1:len of list]
# print(slice[-5:-1])     #negative indexing
"""METHOD IN LIST"""
# list=[9,8,5,1,2,3,4,8]
"""APPEND METHOD = it adds one elemenT at the END"""
# print(list.append(6))                   
# print(list)
"""SORT METHOD = sort list in ASSCENDING ORDER"""
# print(list.sort())                      
# print(list)
"""FOR DESCENDING ORDER"""
# print(list.sort(reverse=True))           
# print(list)
"""REVERSE METHOD = it reverses the list"""
# print(list.reverse())                    
# print(list)
"""INSERT METHOD = list.(indx, adding element )           #insert element at SPECIFIC INDX"""
# print(list.insert(2,10) )
# print(list)    #for accessing all method you have to print original list otherwise it return none
# SORTING in STRING will depend on alphatical order
"""REMOVE METHOD = removes first accurrance of element"""
# list=[9,8,5,1,2,3,4,8]
# print(list.remove(8))
# print(list)
"""POP METHOD = remove el at specific indx"""
# list=[9,8,5,1,2,3,4,8]
# print(list.pop(3))
# print(list)
"""COPY METHOD"""
# list=[9,8,5,1,2,3,4,8]
# print(list.copy())
# print(list)
"""PRACTICE-QUESTIONS"""
#Q1: WAP to ask the user to enter 3 fruit which they want to store in list
# fruit=[]
# f1=input("enter fruit 1 here: ")
# fruit.append(f1)
# f2=input("enter fruit 2 here: ")
# fruit.append(f2)
# f3=input("enter fruit 3 here: ")
# fruit.append(f3)
# print(fruit)
#Q2:WAP to check list contain a palindrome(agey peche same= ma'am) of element
# list1=["m", "a","a","m"]
# copy_list1=list1.copy()
# copy_list1.reverse()
# if copy_list1==list:
#     print("palindrome")
# else:
#     print("not palidrome")