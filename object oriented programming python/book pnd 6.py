'""9AggregationandGrouping""'
# Simpleaggregation
import pandas as pd 
import numpy as np 
# rng =np.random.RandomState(42)      #randomstate creates a random number generator.
# ser =pd.Series(rng.randint(1,5,2))
# print(ser.sum())
# print(ser.mean())
# df=pd.DataFrame({'A':rng.randint(1,5,4), 'B':rng.randint(1,5,4)})
# print(df.mean()) #Column-wise
# print(df.mean(axis=1)) #Row-wise
# describe()method
import seaborn as sns
# planets=sns.load_dataset('planets')
# print(planets.dropna().describe())
# # GroupBy:Split,Apply,Combine
# df=pd.DataFrame({'key':['A', 'B', 'C', 'A','B', 'C'],
# 'data':range(6)})
# print(df.groupby('key').sum())
# # GroupByobjectoperations
# print(planets.groupby('method')['orbital_period'].median())
# # Iterationovergroups
# for (method,group) in planets.groupby('method'):
#     print(f"{method:30s} shape={group.shape}")
#     # Dispatchmethods
# print(planets.groupby('method')['year'].describe())
# Aggregate,filter,transform,apply
rng =np.random.RandomState(0)
df=pd.DataFrame({'key':['A', 'B', 'C', 'A','B', 'C'],
'data1':range(6),
'data2':rng.randint(0, 10, 6)})
# Multipleaggregates
print(df.groupby('key').aggregate(['min',np.median,max]))
# Column-specificaggregation
print(df.groupby('key').aggregate({'data1': 'min', 'data2': 'max'}))
# Filtering
def filter_func(x):
    return x['data2'].std()>4
print(df.groupby('key').filter(filter_func))
