# import pandas as pd

# d = {"A": [10, 20, 30], "B": [15, 25, 35]}
# df = pd.DataFrame(d)

# r = df.corr()
# print(r)
# #Example 1: This code finds correlation between height and weight columns with strong positive correlation.
# import pandas as pd
# d = {"Height": [150, 160, 170, 180], "Weight": [50, 65, 68, 80]}
# df = pd.DataFrame(d)
# print(df.corr())

#Example 2: This code shows negative correlation between two columns using Kendall rank method.
import pandas as pd
d = {"StudyHours": [2, 4, 6, 8], "StressLevel": [8, 7, 5, 6]}
df = pd.DataFrame(d)
print(df.corr(method="kendall"))

#Example 3: This code calculates correlatioimport pandas as pd
d = {"MathMarks": [95, 70, 85, 60, 80], "SportsScore": [60, 75, 65, 80, 70]}
df = pd.DataFrame(d)
print(df.corr(method="spearman")) #n using sperman rank-based method.







