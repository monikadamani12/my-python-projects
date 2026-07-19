"""dictionry is use to store data in key value pair
unodered(no indexing), mutable ,do not allow duplicate keys
syntax=key:value
key cannot change after assigning
list and dict can not use in keys because they mutable but tup can use in keys"""
# dict={
#     "name": "monika",
#     "subject":["python","java", "videographics"],       #we can use list in dict
#     "marks":(98,88, 78),                                #tuple
#     "Clas":"3rdyear",
#     "Num":"78",
#     "is_adult" : True,   
#     22.0 : 23.3,          #can use float value or int as in key too
# }
# print(type(dict))
# print(dict["name"])         #we can access particular val in dict without using indx
# dict["name"]="zainab"       #we can change dict value like this
# dict["caste"]="syed"        #we can make new key value pair too
# print(dict)
#NULL DICTIONARY
# null_dict={}
# null_dict["name"]="monika"          #we can assign value in null dict like this
# null_dict["dept"]="SE"  
# print(null_dict)

#dict={"name":"monika","class":"3rdyear","numb":26,"list_1":[1,2,3,4,5]}

# print(dict)                  #all key
# print(type(dict["name"]) )     #for specific key
# print(dict["class"])
# print(dict["numb"]) 
# print(dict["list_1"][2])
#NESTING IN DICT= dict inside another dict
# student={
#     "name":"urmila",
#     "subject":{
#         "chem":92,
#         "phy":88,
#         "bio":98,
#     }
    
# }
# print(student)
# print(student["subject"]["chem"])       #we can access particular of subj dict like this 

# quiz={
#     "Q1": "what is the capital of pakistan",
#     "Q2": "who is the national poet of pakistan",
#     "Q3": "main river in pakistan",
#     "Q4": "national animal of  pakistan",
#     "Q5": "1st PM of pakistan",
#     "options":"A.islamabad" "B.Iqbal" "C.Indus" "D.Markhor" "E.Liaquat",
# }
# i=0
# while i<len(quiz):
#     mark=0
#     if i==1:
#         print(quiz.get("Q1"))
#         print(quiz.get("option"))
#         user_input=input("enter your option here:")
#         if user_input=='A':
#             mark+=10
#     if i==2:
#             print(quiz.get("Q2"))
#             print(quiz.get("option"))
#             user_input=input("enter your option here:")
#             if user_input=='B':
#                 mark+=10
#     if i==3:
#             print(quiz.get("Q3"))
#             print(quiz.get("option"))
#             user_input=input("enter your option here:")
#             if user_input=='C':
#                 mark+=10
#     if i==4:
#             print(quiz.get("Q4"))
#             print(quiz.get("option"))
#             user_input=input("enter your option here:")
#             if user_input=='D':
#                 mark+=10
#     if i==5:
#             print(quiz.get("Q5"))
#             print(quiz.get("option"))
#             user_input=input("enter your option here:")
#             if user_input=='E':
#                 mark+=10
#DICT METHODS
#1.DICT.KEYS()
dict={
    "name":"monika",
    "subject":["python","java", "videographics"],       #we can use list in dict
    "marks":(98,88, 78),                                #tuple
    "Clas":"3rdyear",
    "Num":"78",
    "is_adult" : True, 
}
# print(len(dict))        #total no of key value pairs
# print(dict.keys())      #return all keys
# print(list(dict.keys()))        #it return all keys in list (type-casting)
# print (len(list(dict.keys())) )  #return lenth of list
#2.DICT.VALUES() METHOD =RETURN ALL POSSIBLE VAL
# print(dict.values())
# print(list(dict.values()))        #return all value in list
# print (len(list(dict.values())) )  #return lenth of list
#3.DICT.ITEMS() METHOD= return all key val pairs as tuple
# print(dict.items())
# print(list(dict.items()))       #returns all item in list
# pair=list(dict.items())
# print(pair[0])              #return key value pair at specific indx
#DICT.GET()METHOD= return the value according to key
# print(dict["name2"])        #it return error because there is no name2 attribute
# print(dict.get("name2"))   #no error ,just return none this is the difference    
#UPDATE METHOD
print(dict.update({"city": "kunri"}))
print(dict.update({"name": "sapna"}))       #it updates existing key
print(dict)