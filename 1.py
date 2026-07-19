# f=open("file.txt", 'r')       #read entire file
# data=f.read()
# print(data)
#f.close()

# f=open("file.txt","w")        #write(over write the file after deleting all previous data)
# f.write("we are learning python" )
# #f.write("\n at walhar acedemy" )
# f.close()
# f=open("file.txt","a")          #append(add new line at end without effecting previous data)
# f.write(" this is java class")
#f.close()
# f=open("file.txt","r")          #readline(read one line at a time)
# line1= f.readline()
# print(line1)
# line2= f.readline()
# print(line2)
# f.close()
# f=open("file.txt", 'r')       
# data=f.read(5)              #read only 5 letters (it count sapces too)
# print(data)
# f.close()
# in r+ = read+overwrite, pointer at start ,no truncate
# f=open("file.txt", "r+")        #it overwrite the previous file
# f.write("at walhar acedemy")
# data=f.read()       #dont read the overwrite file 
# print(data)
# f.close()
#in w+ = read+ overwrite = truncate
# f=open("file.txt", "w+")        
# f.write("at walhar acedemy")
# data=f.read()       
# print(data)
# f.close()
#a+= read + append , pointer(curser) at end

#WITH syntax, as(alias), with automatically close the file we dont need to use close function
# with open("file.txt","r")as f:
#     print(f.read())
# with open("file.txt","w")as f:
#     f.write("by sir jaipal")
"""DELETING THE FILE by using OPERATING SYSTEM OS MODULE(pre installed)
MODULE: is (code liberary ) is a file written by another programmer that generally has a function we can use 
PIP(python installation pakage)= use to install external(that is not pre-installed) module"""
# import os
# os.remove("sample.txt")     #it automatically delete the sample.txt file 
#PRACTICE QUESTION
# # with open("sample.txt", "w")as f:
#     f.write("hi everyone\n we are learning file i/o\n")
#     f.write(" using java\ni like programming in java")
#Q2: REPLACE JAVA INTO PYTHON
# with open("sample.txt", "r")as f:
#     data=f.read()
#     print(data)
#     new_data=data.replace("java", "python")     #data is string so here we used str replace method
#     print(new_data)
# with open("sample.txt", "w")as f:
#     f.write(new_data)
#Q2: search if word LEARNING is exist in file or not
# word="learning"
# with open("sample.txt", "r")as f:
#     data=f.read()
#     if(data.find(word)!=-1 ):
#         print("found")
#     else:
#         "not foundsss"
# def check_for_word():       #same question solved by using function
#     word="learning"
#     with open("sample.txt", "r")as f:
#         data=f.read()
#         if(data.find(word)!=-1 ):
#             print("found")
#         else:
#             "not foundsss"
# check_for_word()  
  
