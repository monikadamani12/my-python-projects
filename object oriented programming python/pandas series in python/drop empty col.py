"""Drop Empty Columns in Pandas
"""
#Create a Sample DataFrame:
# import numpy as np
# import pandas as pd

# df = pd.DataFrame({'FirstName': ['Vipul', 'Ashish', 'Milan'],
#                             "Gender": ["", "", ""],
#                             "Age": [0, 0, 0]})
# df['Department'] = np.nan

# print(df)
#Example 1: Remove All Null Value Columns
# import numpy as np
# import pandas as pd

# df = pd.DataFrame({'FirstName': ['Vipul', 'Ashish', 'Milan'],
#                             "Gender": ["", "", ""],
#                             "Age": [0, 0, 0]})

# df['Department'] = np.nan

# print(df)

# df.dropna(how='all', axis=1, inplace=True)

# print(df)

#Example 2: Replace Empty Strings with Null and Drop Null Columns
# import numpy as np
# import pandas as pd

# df = pd.DataFrame({'FirstName': ['Vipul', 'Ashish', 'Milan'],
#                             "Gender": ["", "", ""],
#                             "Age": [0, 0, 0]})

# df['Department'] = np.nan
# print(df)

# nan_value = float("NaN")
# df.replace("", nan_value, inplace=True)

# df.dropna(how='all', axis=1, inplace=True)

# print(df)

#xample 3: Replace Zeros with Null and Drop Null Columns
# import numpy as np
# import pandas as pd

# df = pd.DataFrame({'FirstName': ['Vipul', 'Ashish', 'Milan'],
#                             "Gender": ["", "", ""],
#                             "Age": [0, 0, 0]})

# df['Department'] = np.nan
# print(df)

# nan_value = float("NaN")
# df.replace(0, nan_value, inplace=True)

# df.dropna(how='all', axis=1, inplace=True)

# print(df)

#Example 4: Replace Both Zeros and Empty Strings with Null and Drop Null Columns
import numpy as np
import pandas as pd

df = pd.DataFrame({'FirstName': ['Vipul', 'Ashish', 'Milan'],
                            "Gender": ["", "", ""],
                            "Age": [0, 0, 0]})

df['Department'] = np.nan
print(df)

nan_value = float("NaN")
df.replace(0, nan_value, inplace=True)
df.replace("", nan_value, inplace=True)

df.dropna(how='all', axis=1, inplace=True)

print(df)