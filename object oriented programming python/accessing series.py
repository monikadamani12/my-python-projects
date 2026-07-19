# import pandas as pd 
# import numpy as np
# # Seriesfromdictionary
# population_dict={'California':38332521, 'Texas':26448193,
# 'NewYork': 19651127, 'Florida':19552860,
# 'Illinois': 12882135}
# population=pd.Series(population_dict)
# #Slicing the Series
# print(population['California':'Illinois'])

# """#1.3PandasDataFrameObject"""
# # CreatingDataFramefromdictionaryofSeries
# area_dict={'California':423967, 'Texas':695662, 'NewYork':141297,
# 'Florida':170312, 'Illinois':149995}
# area=pd.Series(area_dict)
# states=pd.DataFrame({'population':population,'area': area})     #Then we combine both Series into a DataFrame.
# print(states)

# #DataFrameattributes
# print(states.index) #.index shows the row labels.
# print(states.columns) #.columns shows the column names.
# print(states.values) #.values returns only the data (without row and column labels).

# # Addingnewcolumn
# states['density']=states['population']/states['area']   #Pandas divides the population by the area for each state.
# print(states)

# # DataFrameasdictionary
# print(states['area']) #Selectcolumn
# print(states.area) #Attributeaccess(ifnospaces/conflicts)

# # DataFrameas2Darray
# print(states.values) #Rawvalues
# print(states.T) #Transpose

# # loc-explicitindex
# print(states.loc['California']) #Rowbylabel
# print(states.loc['California':'NewYork']) #Slicebylabel
# print(states.loc[:, 'area':'population']) #Column slice

# # iloc-implicitintegerindex
# print(states.iloc[0]) #Firstrow
# print(states.iloc[:3,:2]) #Rowandcolumn slice

# # ix-hybrid(deprecated,use loc/iloc)
# # print(states.ix[:3,:'population'])

# # Booleanmasking
# print(states[states.density>100])
# # Fancyindexing
# print(states.loc[['California', 'Texas'],['population', 'density']])

"""5.Operating on DatainPandas"""
#Universal Functions (UFuncs)
# import numpy as np
# import pandas as pd

# rng = np.random.RandomState(42)

# ser = pd.Series(rng.randint(0, 10, 4))
# print(ser)
#print(np.exp(ser))      #e=2.718**each value  It calculates e raised to the power of each value (e^x).
#Notice that the index stays the same.This is what "UFuncs preserve index" means.

"""Index Alignment"""
# import pandas as pd 
# area = pd.Series({
#     'Alaska':1723337,
#     'Texas':695662,
#     'California':423967
# })

# population = pd.Series({
#     'California':38332521,
#     'Texas':26448193,
#     'NewYork':19651127
# })
# print(population / area)        # #NaNwhereindicesdon'tmatch

"""Fill Missing Values"""
# import pandas as pd 

# A = pd.Series([2,4,6], index=[0,1,2])

# B = pd.Series([1,3,5], index=[1,2,3])
# print(A.add(B,fill_value=0)) #Fill missing with 0 in index

#DataFrameoperations
# import pandas as pd 
# import numpy as np 
# rng =np.random.RandomState(42)
# df=pd.DataFrame(rng.randint(0,10,(3,4)),columns=['A', 'B', 'C','D'])  #(3=rows,4=columns)
# print(np.sin(df*np.pi/4))   #Every number is multiplied by π/4
# np.sin(df * np.pi / 4)  #np.sin() finds the sine of every value in the DataFrame.

"""1.6 Handling Missing Data
Pandas represents missing values as:
NaN → Not a Number
None → Empty value"""
# Detectingnullvalues
# import pandas as pd 
# import numpy as np 
# data=pd.Series([1,np.nan, 'hello', None])
# print(data.isnull())
# #isnull() checks every value.If value exists → False If value is missing → True
# print(data.notnull())       #This is the opposite of isnull().

# # Filteringoutnulls
# print(data[data.notnull()])     #Pandas keeps only rows where notnull() is True.
# print(data.dropna())        #dropna() automatically removes missing values (NaN and None).

# DataFramenullhandling
# import pandas as pd 
# import numpy as np 
# df=pd.DataFrame([[1,np.nan, 2],[2,3,5],[np.nan, 4,6]])
# print(df.dropna()) # DroprowswithanyNaN If any value in a row is missing, the whole row is removed.
# print(df.dropna(axis=1)) #Dropcolumnswith any NaN axis=1 means columns.
# print(df.dropna(axis='columns',how='all')) #Droponlyall-NaNcolumns Drop Only Columns That Are Completely Empty
# print(df.dropna(thresh=3)) #Keep rows with at least 3 non-null values
# #Fillingnullvalues
# print(df.fillna(0)) #Fillwith 0
# print(df.ffill()) #Forwardfill Copy the value from above.
# print(df.bfill()) #Backfill Copy the value from below.
# print(df.ffill(axis=1)) #Forwardfillacrosscolumns axis=1 means move left → right across each row.

"""1.7Hierarchical Indexing(MultiIndex) =A MultiIndex means using more than one index for the same data."""
"""CreatingMultiIndex"""
# import pandas as pd 
# import numpy as np 
# index=pd.MultiIndex.from_tuples([
# ('California',2000),('California',2010),
# ('NewYork',2000),('NewYork',2010),
# ('Texas',2000),('Texas', 2010)
# ])
# populations=[33871648,37253956,18976457, 19378102, 20851820,25145561]
# pop =pd.Series(populations, index=index)
# print(pop)
# # Multi-levelindexing
# print(pop['California']) #AllCaliforniadata
# print(pop[:,2010]) #All2010data
# print(pop.loc['California':'NewYork'] )

# # UnstacktoDataFrame
# pop_df=pop.unstack()    #unstack() moves one level of the index (Year) into columns.
# print(pop_df)
# # StackbacktoSeries
# print(pop_df.stack())   #It converts the DataFrame back into the original MultiIndex Series.Convert columns back into an index.
# MultiIndexDataFrame
import pandas as pd 
import numpy as np 
index=pd.MultiIndex.from_product([[2013, 2014],[1,2]], names=['year', 'visit'])
columns=pd.MultiIndex.from_product([['Bob', 'Guido', 'Sue'],['HR','Temp']],
names=['subject', 'type'])
data=np.round(np.random.randn(4,6),1)
health_data=pd.DataFrame(data,index=index,columns=columns)
print(health_data)
# IndexingMultiIndexDataFrame
print(health_data['Guido', 'HR']) #Single column
print(health_data.loc[:,('Bob', 'HR')]) #Usingtuple
# IndexSliceforcomplexslicing
idx =pd.IndexSlice
print(health_data.loc[idx[:, 1],idx[:, 'HR']])
# RearrangingMultiIndex
print(health_data.groupby(level='year').mean())    
