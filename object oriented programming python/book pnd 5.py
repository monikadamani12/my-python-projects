#CombiningDatasets:ConcatandMerge
# Concatenation
import pandas as pd 
ser1=pd.Series(['A','B', 'C'],index=[1,2,3])
ser2=pd.Series(['D','E', 'F'],index=[4,5,6])
print(pd.concat([ser1,ser2]))
# Concatwithkeys(hierarchicalindex)
print(pd.concat([ser1,ser2],keys=['x', 'y']))
# DataFrameconcatenation
df1 =pd.DataFrame({'A':['A0', 'A1'], 'B':['B0', 'B1']})
df2 =pd.DataFrame({'A':['A2', 'A3'], 'B':['B2', 'B3']})
print(pd.concat([df1,df2],ignore_index=True))
print(pd.concat([df1,df2],ignore_index=False))
# Concatwithdifferentcolumns
df3 =pd.DataFrame({'B':['B2', 'B3'], 'C':['C2', 'C3']})
print(pd.concat([df1,df3],join='inner')) #Intersection
print(pd.concat([df1,df3],join='outer')) #Union(default)