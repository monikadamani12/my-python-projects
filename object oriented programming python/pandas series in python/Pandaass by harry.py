
# import pandas as pd  
# data1 = {'Name': ['Jai', 'Princi', 'Gaurav', 'Anuj'],
#          'Age': [27, 24, 22, 32],
#          'Address': ['Nagpur', 'Kanpur', 'Allahabad', 'Kannuaj'],
#          'Qualification': ['Msc', 'MA', 'MCA', 'Phd']}
# df=pd.DataFrame(data1)
# print(df.head(2))       #show just frst 2 rows on top
# print(df.tail(2))       #show 2 lowest last rows
# print(df.describe())    #describe everything

import pandas as pd 
data= {'name':['monika', 'bhawna', 'muskan'],
       'age':[20,22,23],
       'city':['umerkot','kunri','mpk']}
df=pd.DataFrame(data)      
#print(df)
print(data['name'][1])  #returns name coulmns 2nd index value
df.index=['1st','2nd','3rd']        #customized index
print(df)