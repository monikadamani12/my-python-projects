#REVERSE
# i=5
# while(i>0):
#     print(i)
#     i-=1
    
# i=0
# while(i<5):
#     print(i)
#     i+=1
#TABLE PROGRAM
# x=int(input("enter the number"))
# i=1
# while(i<=10):
#     print(i,"*",x,i*x)
#     i+=1
#AVERAGE
# sum=0
# i=10 
# while(i<20):
#     x=int(input("enter the number:"))
#     sum+=x
#     i+=1
#     total_avg=sum/10
# print(total_avg)
# name=input("enter your name here:")
# x=0
# while x<=10:
#     x+=1
#     print(name)
# x=1
# while x<=10:
#     print(x)
#     x=x+1
#TABLE
# num=int(input("enter the number here:"))
# x=1
# while x<=10:
#     print(f"{num}*{x}={num*x} ")    #print(num ,"*",x,"=",num*x)  
#     x+=1
    
#VOWEL COUNTER
# word=input("enter the word:")
# count=  0
# i=  0
# vowel="aeiouAEIOU"
# while i < len(word):
#     if word[i] in vowel:
#         count += 1
#     i += 1
# print("number of vowels:",count)     
#CHARACTER FIND
sentence=input("enter the sentence or word here:")
char=input("enter the char here:")
count=  0
i=  0
while i<len(sentence):
    if sentence[i] in char:
        count+=1
    i+=1
print("the number of t char is:",count)    
    
