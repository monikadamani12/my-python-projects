# import pandas as pd
# list=["i","am", "learning", "python", "and", "pandas"]
# df=pd.DataFrame(list)
# print(df)
# import pandas as pd
# D={"name": ["sunil", "ahmed", "Humza", "Abdullah", "Rakesh"],
#    "age": [14,15, 16, 10, 11]}
# df=pd.DataFrame(D)
# print(df)
import pandas as pd
import numpy as np
D={"A": [1,2,3,4],
   "B": [5,6,7,8],
   "C": [9,10,11,12]}
array1=np.array(["A"])
array2=np.array(["B"])
array3=np.array(["C"])
df=pd.DataFrame(D)
print(df)