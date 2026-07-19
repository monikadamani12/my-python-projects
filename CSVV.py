import csv
list=[]
f=open("d.csv","r")
reader=csv.reader(f)
for row in reader:
   name=row[0]
   marks=int(row[1])
   if marks>=80: grade="A"
   elif marks>=60: grade="B"
   elif marks>=50: grade="C"
   elif marks>=40: grade="D"
   else:
       print(  "fail")
       
   
   