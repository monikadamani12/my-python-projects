import csv
bill=0
f=open("inventory.csv","r+")
reader=csv.DictReader(f)
writer=csv.writer(f)
# writer.writerow(["one", "two","three"])
for row in reader:
    print(row)
    item=input("enter the id here: ")
    qty=int(input("enter the quantity of item: "))
    if item==row["name"]:
        price=int(row["price"])
        bill=price *qty
        print("item",row["name"])
        print("total bill",bill)
        

        

          