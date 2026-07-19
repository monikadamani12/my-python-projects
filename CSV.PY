#csv= COMMA SEPARATED FILE
import csv
list=[]
f=open("d.csv","r")
reader=csv.reader(f)
for row in reader:
   list.append()
# with open("data.csv",'w')as file:         #write list
#     writer=csv.writer(file)
#     writer.writerow(["one", "two","three"])
# with open("data.csv",'a+')as file:        #append list
#     writer=csv.writer(file)s
#     data=[["a","b","c"]]  
#     writer.writerow(data)
# with open("data.csv","r") as file:        #read dict
#     reader=csv.DictReader(file)
#     for row in reader:
#         print(row)
# with open("data.csv","w", newline="") as file:        #write dict
#     fields=["name", "age", "city"]
#     writer=csv.DictWriter(file, fieldnames= fields)
#     writer.writeheader()
#     writer.writerow({"name":"monika", "age" :20, "city":"umerkot"})

# with open("data.csv","a+", newline="") as file:     #append dict
#     fields=["name", "age", "city"]
#     writer=csv.DictWriter(file, fieldnames= fields)
#     writer.writeheader()
#     writer.writerow({"name":"monika", "age" :20, "city":"umerkot"})
