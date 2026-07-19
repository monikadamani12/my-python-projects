"""Creating a Pandas Series
A Pandas Series is like a single column of data in a spreadsheet. 
It is a one-dimensional array that can hold many types of data such as numbers,
words or even other Python objects"""

"""Creating an Empty Pandas Series"""
# import pandas as pd

# ser = pd.Series()

# print(ser)
"""Creating a Series from a NumPy Array"""
# import pandas as pd
# import numpy as np

# data = np.array(['g', 'e', 'e', 'k', 's'])

# ser = pd.Series(data)
# print(ser)

"""Creating a Series from a List"""
# import numpy as np
# import pandas as pd
# list1=["a","b","c","d"]

# ser = pd.Series(list1)

# print(ser)
"""Creating a Series from a Dictionary"""
# import pandas as pd

# data_dict = {'Geeks': 10, 'for': 20, 'geeks': 30}

# ser = pd.Series(data_dict)
# print(ser)
# """Creating a Series Using NumPy Functions"""
# import numpy as np
# import pandas as pd

# # ser = pd.Series(np.linspace(1, 10, 5))
# ser = pd.Series(np.linspace(1, 20, 5))


# print(ser)
"""Creating a Series Using range()"""
# import pandas as pd

# ser = pd.Series(range(5, 15))
# print(ser)
"""Creating a Series Using List Comprehension"""
import pandas as pd
#ser=pd.Series(range(1,10,2), index=[x for x in 'gfedcba']    )
ser=pd.Series(range(11,111,11), index=[x for x in range(1,11)]    )
print(ser)