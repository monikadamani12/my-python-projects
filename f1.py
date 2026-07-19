f=open("f.txt","r")
data=f.read()
word="urmi"
if word in data:
    print("found")
else:
    print("not found")