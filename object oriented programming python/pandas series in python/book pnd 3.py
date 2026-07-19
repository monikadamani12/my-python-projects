# import pandas as pd 
# import numpy as np
# """#1.3PandasDataFrameObject"""

# population_dict={'California':38332521, 'Texas':26448193,
# 'NewYork': 19651127, 'Florida':19552860,
# 'Illinois': 12882135}
# population=pd.Series(population_dict )
#  CreatingDataFramefromdictionaryofSeries
# area_dict={'California':423967, 'Texas':695662, 'NewYork':141297,
# 'Florida':170312, 'Illinois':149995}
# area=pd.Series(area_dict)
# states=pd.DataFrame({'population':population,'area': area})     #Then we combine both Series into a DataFrame.
# print(states)

# #DataFrameattributes
# print(states.index) #.index shows the row labels or keys.
# print(states.columns) #.columns shows the column names.
# print(states.values) #.values returns only the data (without row and column labels).

"""another example of creating dataframe from dict of series """
import pandas as pd 
import numpy as np 
marks_dict={ 'ali':88, 'rabia':89 ,'sadia':90}
marks_ser=pd.Series(marks_dict)
age_dict={'ali':18, 'rabia':19 ,'sadia':20}
age_ser=pd.Series(age_dict)
#creating data frame
student=pd.DataFrame({ "Marks": marks_ser,
                       "Ages" :age_ser})
print(student)
#print(student.values)
#print(student.index)
#print(student.columns)
student["total"] = student["Marks"] + student["Ages"]
print(student)
