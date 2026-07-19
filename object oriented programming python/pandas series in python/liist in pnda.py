# import pandas as pd
# data= df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/data1.csv",index_col="Name")
# print("dataset")
# print(data.head(3))
# first=df.loc[:,["salary","jobtitle", "Dept"]]
# print(first)
# import pandas as pd
# data= df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/data1.csv")
# data_list=df.values.tolist()
# print(data_list)
import pandas as pd
df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/data1.csv",usecols=["employeeID","Name","Dept","Jobtitle","salary"])
df1=df.iloc[5:10]
print(df)
print(df1)


