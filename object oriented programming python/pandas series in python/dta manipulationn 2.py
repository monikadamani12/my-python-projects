import pandas as pd
df = pd.DataFrame()

df['Name'] = ['John', 'Emma', 'Liam', 'Olivia']
df['Age'] = [20, 19, 21, 18]
df['Student'] = [True, True, False, True]

print(df)
#Adding Row to DataFrame
new_row = pd.DataFrame([['Sophia', 22, False]], columns=['Name', 'Age', 'Student'])
df = pd.concat([df, new_row], ignore_index=True)
print(df)
#Getting Shape and Info
print(df.shape)
print(df.info())
#Statistical Summary
print(df.describe())
#Dropping Columns
df2 = df.drop('Age', axis=1)
print(df2)
#Dropping Rows
df2 = df2.drop(2, axis=0)
print(df2)
#Selecting Data from DataFrame
print(df['Name'])
print(df[['Name', 'Age']])
print(df.loc[0])
#Filtering Data
print(df[df['Age'] > 19])
#Sorting Data
print(df.sort_values(by='Age'))