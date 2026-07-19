"""Pandas (stands for Python Data Analysis) is an open-source software library 
designed for data manipulation and analysis. 
pandas: This name is derived for the term "panel data" which is econometrics terms of data sets."""
#creating empty data frame = An empty Pandas DataFrame is a table with no data, though it can have defined columns or indexes
# import pandas as pd
# df = pd.DataFrame()
# print(df)

"""Creating a DataFrame from a List
Pandas automatically assigns index values to the rows when you pass a list.
Each item in the list becomes a row.
The DataFrame consists of a single unnamed column.
"""
# import pandas as pd
# lst = ['m','o', 'n','i','k', 'a']
# df = pd.DataFrame(lst)
# print(df)

"""Creating DataFrame from dict of Numpy Array
Each key in the dictionary represents a column name and
the corresponding NumPy array provides the values for that column."""

# import numpy as np
# import pandas as pd

# data = { 'A': np.array([1, 4, 7]),
#          'B': np.array([2, 5, 8]),
#          'C': np.array([3, 6, 9]) }
# df = pd.DataFrame(data)
# print(df)

"""Creating a DataFrame from a List of Dictionaries  
each dictionary represents a row. key = column name . 
This is useful for handling structured data from APIs or JSON,
and is commonly used in web scraping and API processing.
"""
# import pandas as pd
# data = [
#     {'name': 'Mike', 'degree': 'MBA', 'score': 90},
#     {'name': 'Dan', 'degree': 'BCA', 'score': 40},
#     {'name': 'Emilia', 'degree': 'M.Tech', 'score': 80},
# ]
# df = pd.DataFrame(data)
# print(df)



"""Each dictionary = One row
Keys = Column names
Missing key = NaN
index=[] = Custom row names"""
# import pandas as pd
# Initialize data of lists
# data = [{'b': 2, 'c': 3}, {'a': 10, 'b': 20, 'c': 30}]      #NaN (Not a Number)= missing value There is no a key in the first row.
# Creates pandas DataFrame by passing
# Lists of dictionaries and row index.
# df = pd.DataFrame(data, index=['first', 'second'])      #it gives customized name of index

# print(df)

"""Creating a DataFrame from Another DataFrame
original_df[['Name']] → Creates a new DataFrame with only the 'Name' column.
The original DataFrame remains unchanged"""

# import pandas as pd
# original_df = pd.DataFrame({
#     'Name': ['Tom', 'Nick', 'Krish', 'Jack'],
#     'Age': [20, 21, 19, 18]
# })

# new_df = original_df[['Name']]        #new DataFrame with only the 'Name' column
# new_df = original_df[['Name','Age' ]]     #new DataFrame with  the 'Name' and Age column
# print(new_df)

# import pandas as pd
# list=["i","am", "learning", "python", "and", "pandas"]
# df=pd.DataFrame(list)
# print(df)
import pandas as pd
data=[["ali",10],["asad", 12],["salama", 11]]
x=pd.DataFrame(data, columns=["name" ,"age"],index=["1st","2nd","3rd"])
print(x)        