"""block of statement that perform specific task
synatx= Def function_name(parameter 1, parameter 2):
    work perform
    return val
parameter = are variable name as input"""
# def sum(num):
#     i=0
#     sum=0
#     while(i<len(num)):
#         sum+=int(num[i])
#         i+=1
#     return sum
# x=input("enter the number here: ")
# y=sum(x)
# print(y)
# def length_conversion (length,unit):
#     mm=1000*length
#     cm=100*length
#     dm=10*length
#     km=0.001*length
#     inches=12*length
#     centimeter=30.48*length
#     meter=0.34*length
#     if unit=="mm":
#         print(length,"is equal to",mm,"mm")
#     elif unit=="cm":
#         print(length,"is equal to",cm,"cm")
#     elif unit=="dm":
#         print(length,"is equal to",dm,"dm")
#     elif unit=="km":
#         print(length,"is equal to",km,"km")
#     elif unit=="inches":
#         print(length,"is equal to",inches,"inches")
#     elif unit=="centimeter":
#         print(length,"is equal to",centimeter,"centimeter")
#     elif unit=="meter":
#         print(length,"is equal to",meter,"meter")
#     else:
#         print("nothing")
#     return 0
# length=int(input("enter the number here:"))
# unit=input("enter the unit here:")
# l1=length_conversion(length,unit)
def greeeting (name):
    return name
name=input( "enter the name  here : ")
x=greeeting(name)
print("hello", x)