import pandas as pd 
import numpy as np
"""PandasSeriesObject"""
# CreatingaSeries
data=pd.Series([0.25,0.5,0.75,1.0])
print(data)
# Accessingvaluesandindex
print(data.values) 
#print(data.index)
# Customindex
# data=pd.Series([0.25,0.5,0.75,1.0],index=['a', 'b', 'c', 'd'])
# print(data['b'])      #Accessing by Custom Index

"another example of pandas series object"