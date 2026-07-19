# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df)
#OPERATION
#1.df.head() if we mention number it executes only these on top
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.head(1))


#2. df.tail() use to executes line from end
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.tail(1))

#3. df.shape = no of rows and coulmns
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.shape)

#4. df.columns = mention all coulmn names
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.columns)
# print(df.name)   #executes all data from only mentioned column
#print(df[["name", "id" ,"dept"]])       #for multiple columns data

#5. df.size = no of coulmn * no of values
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.size)

#6.df.dtypes = show what type of data is stored
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.dtypes)


#7. df.values= show all values separately in commas
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.values)

#df.index show index start, stop, step
# import pandas as pd 
# df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
# print(df.index)

#slicing  df.iloc= show integer location(iloc)
import pandas as pd 
df=pd.read_csv("C:/Users/PC/New folder/pythonprogram.py/object oriented programming python/pandas series in python/student.csv")
#print(df.iloc[0:3])
#print(df.iloc[:,0:2])   #data of coulmn is after comma 
print(df.iloc[0,3])    #0 row, and 3 coulmn
#print(df[df["dept"]=="IT"])


