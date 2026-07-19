# import module
# import pandas as pd

# # assign data
# dataFrame = pd.DataFrame({'Name': [' RACHEL  ', ' MONICA  ', ' PHOEBE  ',
#  '  ROSS    ', 'CHANDLER', ' JOEY    '],
                          
# 'Age': [30, 35, 37, 33, 34, 30],
                    
# 'Salary': [100000, 93000, 88000, 120000, 94000, 95000],
                          
# 'JOB': ['DESIGNER', 'CHEF', 'MASUS', 'PALENTOLOGY',
#                                   'IT', 'ARTIST']})

# # display dataframe
# print(dataFrame)



# import module
import pandas as pd

# assign data
df = pd.DataFrame({'Name': [' RACHEL  ', ' MONICA  ', ' PHOEBE  ','  ROSS    ', 'CHANDLER', ' JOEY    '],
                          
                  'Age': [30, 35, 37, 33, 34, 30],
                          
                  'Salary': [100000, 93000, 88000, 120000, 94000, 95000],
                          
                  'JOB': ['DESIGNER', 'CHEF', 'MASUS', 'PALENTOLOGY','IT', 'ARTIST']})
# filter dataframe
#print(df.loc[(df['Salary']>=100000) & (df['Age']< 40) & (df['JOB'].str.startswith('D')),
                    #['Name','JOB']])            #use of multiple conditions
# print(df.loc[(df['Salary']>=94000) & (df['Age']<= 34) & (df['JOB'].str.startswith('I')),
#                     ['Name','JOB']])            #use of multiple conditions

print(df.loc[(df['Salary'] <= 100000) & (df['Age'] > 30) & (df['Age'] <= 35), ['Name', 'Age', 'Salary']])