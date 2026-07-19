import pandas as pd
data= df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/data1.csv",index_col="Name")
print("dataset")
print(data.head(3))
first=df.loc[:,["salary","jobtitle", "Dept"]]
print(first)