"""Sorting a DataFrame by a Single Column
The sort_values() method in Pandas makes it easy to sort our DataFrame by a single column. 
By default, it sorts in ascending order but we can customize this.
"""
# import pandas as pd
# data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
#         'Age': [25, 30, 35, 40],
#         'Score': [85, 90, 95, 80]}
# df = pd.DataFrame(data)

#sorted_df = df.sort_values(by='Age')
#print(sorted_df)
# sorted_df2 = df.sort_values(by='Score')

"""Sorting a DataFrame by Multiple Columns"""
# import pandas as pd
# data = {'Name': ['Alice', 'Bob', 'Charlie', 'David'],
#         'Age': [25, 30, 35, 40],
#         'Score': [85, 90, 95, 80]}
# df = pd.DataFrame(data)
# # sorted_df2 = df.sort_values(by=['Score','Age'])     # here score got more prefrence
# # print(sorted_df2)
# sorted_df2 = df.sort_values(by=['Age','Score'])     # here age got more prefrence
# print(sorted_df2)
"""Sorting DataFrame with Missing Values
In real-world datasets, missing values (NaNs) are common. By default sort_values() places NaN values at the end.
If we need them at the top, we can use the na_position parameter."""
# import pandas as pd
# data_with_nan = {"Name": ["Alice", "Bob", "Charlie", "David"],"Age": [28, 22, None, 22]}
# df_nan = pd.DataFrame(data_with_nan)

# # sorted_df = df_nan.sort_values(by="Age", na_position="first")       #nan on 1st position
# # print(sorted_df)
# sorted_df = df_nan.sort_values(by="Age", na_position="last")       #nan on last position
# print(sorted_df)

"""Choosing a Sorting Algorithm
Pandas provides different sorting algorithms that 
we can choose using the kind parameter.
1.QuickSort (kind='quicksort'):"""
# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
#     "Age": [28, 22, 25, 22, 28],
#     "Score": [85, 90, 95, 80, 88]
# }
# df = pd.DataFrame(data)

# sorted_df = df.sort_values(by='Age', kind='quicksort')
# print(sorted_df)

"""2. MergeSort (kind='mergesort'): 
Divides the dataset into smaller subarrays,
sorts them and then merges them back together in sorted order."""
# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
#     "Age": [28, 22, 25, 22, 28],
#     "Score": [85, 90, 95, 80, 88]
# }
# df = pd.DataFrame(data)

# sorted_df = df.sort_values(by='Age', kind='mergesort')
# print(sorted_df)
"""3. HeapSort (kind= 'heapsort'): 
It is another comparison-based sorting algorithm that builds a heap data structure to systematically extract 
the largest or smallest element and reorder the dataset.
"""
# import pandas as pd

# data = {
#     "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
#     "Age": [28, 22, 25, 22, 28],
#     "Score": [85, 90, 95, 80, 88]
# }
# df = pd.DataFrame(data)

# sorted_df = df.sort_values(by='Age', kind='heapsort')
# print(sorted_df)

"""6. Applying Custom Sorting Logic
We can also apply custom sorting logic using the key parameter. 
This is useful when we need to sort strings in a specific way such as ignoring case sensitivity.
"""
# import pandas as pd
# data = {
#     "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
#     "Age": [28, 22, 25, 22, 28],
#     "Score": [85, 90, 95, 80, 88],
#     "City" :["Umerkot","Kunri", "Karachi", "Hyd","Mpk"]
# }
# df = pd.DataFrame(data)

# # sorted_df = df.sort_values(by='Name', key=lambda col: col.str.lower())
# # print(sorted_df)
# sorted_df = df.sort_values(by='City', key=lambda col: col.str.lower())
# print(sorted_df)
"""6. Applying Custom Sorting Logic
We can also apply custom sorting logic using the key parameter.
This is useful when we need to sort strings in a specific 
way such as ignoring case sensitivity."""
import pandas as pd
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [28, 22, 25, 22, 28],
    "Score": [85, 90, 95, 80, 88]
}
df = pd.DataFrame(data)

sorted_df = df.sort_values(by='Name', key=lambda col: col.str.lower())
print(sorted_df)