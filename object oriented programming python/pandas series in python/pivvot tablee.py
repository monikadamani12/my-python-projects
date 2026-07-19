"""A pivot table is a statistical table that summarizes a substantial table like a big dataset.
It is part of data processing. """

#Creating a Sample DataFrame
# importing pandas
# import pandas as pd

# # creating dataframe
# df = pd.DataFrame({'Product': ['Carrots', 'Broccoli', 'Banana', 'Banana',
#                                'Beans', 'Orange', 'Broccoli', 'Banana'],
#                    'Category': ['Vegetable', 'Vegetable', 'Fruit', 'Fruit',
#                                 'Vegetable', 'Fruit', 'Vegetable', 'Fruit'],
#                    'Quantity': [8, 5, 3, 4, 5, 9, 11, 8],
#                    'Amount': [270, 239, 617, 384, 626, 610, 62, 90]})
# print(df)
# #Create a Pivot Table in Pandas
# pivot = df.pivot_table(index=['Product'],
#                        values=['Amount'],
#                        aggfunc='sum')
# print(pivot)

#Example 2: Get the Total Sales of Each Category
# import pandas as pd
# df = pd.DataFrame({'Product': ['Carrots', 'Broccoli', 'Banana', 'Banana',
#                                'Beans', 'Orange', 'Broccoli', 'Banana'],
#                    'Category': ['Vegetable', 'Vegetable', 'Fruit', 'Fruit',
#                                 'Vegetable', 'Fruit', 'Vegetable', 'Fruit'],
#                    'Quantity': [8, 5, 3, 4, 5, 9, 11, 8],
#                    'Amount': [270, 239, 617, 384, 626, 610, 62, 90]})
# print(df)
# pivot = df.pivot_table(index=['Category'],
#                        values=['Amount'],
#                        aggfunc='sum')
# print(pivot)

#Example 3: Get Total Sales by Category and Product Both
# import pandas as pd
# df = pd.DataFrame({'Product': ['Carrots', 'Broccoli', 'Banana', 'Banana',
#                                'Beans', 'Orange', 'Broccoli', 'Banana'],
#                    'Category': ['Vegetable', 'Vegetable', 'Fruit', 'Fruit',
#                                 'Vegetable', 'Fruit', 'Vegetable', 'Fruit'],
#                    'Quantity': [8, 5, 3, 4, 5, 9, 11, 8],
#                    'Amount': [270, 239, 617, 384, 626, 610, 62, 90]})
# print(df)
# pivot = df.pivot_table(index=['Product', 'Category'],
#                        values=['Amount'], aggfunc='sum')
# print(pivot)

#Example 4: Get the Mean, Median, Minimum Sale by Category
# import pandas as pd
# df = pd.DataFrame({'Product': ['Carrots', 'Broccoli', 'Banana', 'Banana',
#                                'Beans', 'Orange', 'Broccoli', 'Banana'],
#                    'Category': ['Vegetable', 'Vegetable', 'Fruit', 'Fruit',
#                                 'Vegetable', 'Fruit', 'Vegetable', 'Fruit'],
#                    'Quantity': [8, 5, 3, 4, 5, 9, 11, 8],
#                    'Amount': [270, 239, 617, 384, 626, 610, 62, 90]})
# print(df)
# # 'mean', 'min'} will get median, mean and
# # minimum of sales respectively
# pivot = df.pivot_table(index=['Category'], values=['Amount'],
#                        aggfunc={'median', 'mean', 'min'})
# print(pivot)

#Example 5: Get the Mean, Median, Minimum Sale by Product
import pandas as pd
df = pd.DataFrame({'Product': ['Carrots', 'Broccoli', 'Banana', 'Banana',
                               'Beans', 'Orange', 'Broccoli', 'Banana'],
                   'Category': ['Vegetable', 'Vegetable', 'Fruit', 'Fruit',
                                'Vegetable', 'Fruit', 'Vegetable', 'Fruit'],
                   'Quantity': [8, 5, 3, 4, 5, 9, 11, 8],
                   'Amount': [270, 239, 617, 384, 626, 610, 62, 90]})
# print(df)
pivot = df.pivot_table(index=['Product'], values=['Amount'],
                       aggfunc={'median', 'mean', 'min'})
print(pivot)
