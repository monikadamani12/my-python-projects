# import pandas as pd

# data1 = {'Name': ['Jai', 'Princi', 'Gaurav', 'Anuj'],
#          'Age': [27, 24, 22, 32],
#          'Address': ['Nagpur', 'Kanpur', 'Allahabad', 'Kannuaj'],
#          'Qualification': ['Msc', 'MA', 'MCA', 'Phd']}

# data2 = {'Name': ['Abhi', 'Ayushi', 'Dhiraj', 'Hitesh'],
#          'Age': [17, 14, 12, 52],
#          'Address': ['Nagpur', 'Kanpur', 'Allahabad', 'Kannuaj'],
#          'Qualification': ['Btech', 'B.A', 'Bcom', 'B.hons']}

# df = pd.DataFrame(data1, index=[0, 1, 2, 3])

# df1 = pd.DataFrame(data2, index=[4, 5, 6, 7])

# #print(df, "\n\n", df1)
# #concantination      

# #frames = [df, df1]

# res1 = pd.concat([df, df1])
# print(res1)
""" Concatenating DataFrames by Setting Logic on Axes
We can modify the concatenation by setting logic on the axes. 
Specifically we can choose whether to take the Union (join='outer') or 
Intersection (join='inner') of columns."""
# import pandas as pd

# data1 = {'Name': ['Jai', 'Princi', 'Gaurav', 'Anuj'],
#          'Age': [27, 24, 22, 32],
#          'Address': ['Nagpur', 'Kanpur', 'Allahabad', 'Kannuaj'],
#          'Qualification': ['Msc', 'MA', 'MCA', 'Phd'],
#          'Mobile No': [97, 91, 58, 76]}

# data2 = {'Name': ['Gaurav', 'Anuj', 'Dhiraj', 'Hitesh'],
#          'Age': [22, 32, 12, 52],
#          'Address': ['Allahabad', 'Kannuaj', 'Allahabad', 'Kannuaj'],
#          'Qualification': ['MCA', 'Phd', 'Bcom', 'B.hons'],
#          'Salary': [1000, 2000, 3000, 4000]}

# df = pd.DataFrame(data1, index=[0, 1, 2, 3])

# df1 = pd.DataFrame(data2, index=[3, 4, 6, 7])

# #print(df, "\n\n", df1)
#res2 = pd.concat([df, df1],axis=0 join='inner')
# #res3 = pd.concat([df, df1], axis=1, join='outer')

#print(res2)
#print(res3)

"""Concatenating DataFrames by Ignoring Indexes
Sometimes the indexes of the original DataFrames may not be relevant.
We can ignore the indexes and reset them using the ignore_index argument.
This is useful when we don't want to carry over any index information.
"""

# import pandas as pd 
  
# data1 = {'Name':['Jai', 'Princi', 'Gaurav', 'Anuj'], 
#         'Age':[27, 24, 22, 32], 
#         'Address':['Nagpur', 'Kanpur', 'Allahabad', 'Kannuaj'], 
#         'Qualification':['Msc', 'MA', 'MCA', 'Phd'],
#         'Mobile No': [97, 91, 58, 76]} 

# data2 = {'Name':['Gaurav', 'Anuj', 'Dhiraj', 'Hitesh'], 
#         'Age':[22, 32, 12, 52], 
#         'Address':['Allahabad', 'Kannuaj', 'Allahabad', 'Kannuaj'], 
#         'Qualification':['MCA', 'Phd', 'Bcom', 'B.hons'],
#         'Salary':[1000, 2000, 3000, 4000]} 
  
# df = pd.DataFrame(data1,index=[0, 1, 2, 3])
  
# df1 = pd.DataFrame(data2, index=[2, 3, 6, 7]) 
  
  
# print(df, "\n\n", df1)
# res = pd.concat([df, df1], ignore_index=True)
 
# print(res)