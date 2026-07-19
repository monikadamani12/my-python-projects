user_input=input("enter the text here: ")
user_operation=input("enter operation(upper,lower,save) here:")
if user_operation=="save":
    my_list=[user_input]
    print(my_list)
elif user_operation=="upper":
    upper=user_input.upper()
    print(upper)
elif user_operation=="lower":
    lower=user_input.lower()
    print(lower)
else:
   print(  "invalid" )