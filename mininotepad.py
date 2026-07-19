print("WELCOME TO MINI-NOTEPAD")
print("file: \n 1.open \n 2.new \n 3.close \n" ,
      "edit: \n 1.read \n 2.write \n 3.copy \n 4.paste")
choice=input("enter the choice (file or edit) here: ")
if choice=="file":
    file_name=input("enter the file name here that u want to(open, new, close): ")
    functionality=input("enter the function(open, new, close ) here ")
    if functionality=="open":
        f=open(file_name, "r")
        data= f.read()
        print(data)
    elif functionality=="new":
         f=open(file_name, "x")
    elif functionality=="close":
        f=open(file_name, "r")
        f.close()
    else:
        print("invalid functionality")
elif choice=="edit":
        file_name=input("enter the file name here that u want to ( read,  write , copy ,paste): ")
        functionality=input("enter the function(read, write , copy, paste ) here ")
        if functionality=="read":
            f=open(file_name, "r")
            data=f.read()
            print(data)
        elif functionality=="write":
            user_text=input("enter your text here you want to write: ")
            f=open(file_name, "a+")
            f.write(user_text)
        elif functionality=="copy":
            file_copy=input("enter the file u want to copy: ")
            f=open(file_copy,"r")
            data=f.read()
            g=open(file_name,"a+")
            f.write(data)
        else:
            print("invalid functionality")
else:
    print("invalid operation")
        
             
            