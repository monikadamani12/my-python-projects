# import pandas as pd
# list=["i","am", "learning", "python", "and", "pandas"]
# df=pd.DataFrame(list)
# print(df)
import pandas as pd
data=[["ali",10],["asad", 12],["salama", 11]]
x=pd.DataFrame(data, columns=["name" ,"age"],index=["1st","2nd","3rd"])
print(x)        