""" 3 fundamental of for loop 
1.start
2.stop
3.step
syntax: for i in range(start,stop,step):
"""
# num=[1,2,3,4,5,6,7,8,9,10]
# for val in num:
#     print(val)
# str="apna collage"
# for char in str:
#     if(char=='o' ):
#         print("o char found")
#         break
#     print(char)
# else:
#     print("end")
# el=[1,4,9,16,45]
#DICE GAME PROGRAM
# import random           #IMPORT means bring something from outside
# #RANDOM is a built in python libaray/module
# x=random.randint(1,6)       #it means random integers btw a and b 1 and 6 are included too
# print(x)
# player1=0
# player2=1
# for i in range(1,40):
#    x=random.randint(1,6)
#    print(x)
# import random
# p1=0
# p2=0
# for i in range (1,21):
#     x=random.randint(1,6)
#     p1+=x
# for i in range (21,41):
#     x=random.randint(1,6)
#     p2+=x
# print("player1 score =",p1)
# print("player2 score =",p2)
# if p1>p2:
#         print("congratulation player1")
# elif p1<p2:
#         print("congratulation player2")
# else:
#     print("congratulation both players")
# n=int(input("enter start no:"))
# m=int(input("enter end no:"))
# z=m+1       #add 1 with end value because for loop at -1
# for i in range(n,z):
#     m+=1
#     print (i)
# m=int(input("enter start no:"))
# n=int(input("enter end no:"))
# for i in range(m,n,-1):
#     print (i)
#     m-=1
# for i in range (1,100):
#     if i%3==0:
#         print(i)
# m=int(input("enter num1:"))
# n=int(input("enter num2:"))
# for i in range(m,n):
#     div=int(input("enter num3:"))
#     if i%div==0:
#         print(i)
# total_bill=0
# n=int(input("enter the number of product here: "))
# for i in range(n):
#     price=int(input("enter the price here: "))
#     quantity=int(input("enter the quantity here :"))
#     total_bill=price+quantity
# print("ur total bill is ", total_bill)
# if total_bill>=2000:
#     discount=total_bill*10/100
#     print(total_bill-discount)
# total_mark=0
# sub=int(input("enter the no of subject here: "))
# for i in range(sub):
#     m1=int(input("enter the marks here: "))
#     total_mark+=m1
#     print(m1/total_mark)
# name="monika"
# age=20
# print("my name is", name, "my age is ", age)
# print(f"my name is {name}. my age is{age}.")            #print by using f statement
"""STAR"""
x=int(input("enter the value of x here: "))
for i in range(1,x):
    print("*"*i)

    
