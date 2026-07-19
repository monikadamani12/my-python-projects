"""pandas use to store tabular data using dataframe.
DATA FRAME  is 2D labelled data structure like a tables in database
every dataframe contain row and coulum therefore has a both row and coulmn index
each column can have diff type of value"""
#MANUAL WAY
import pandas as pd
stud_data=[(1,"monika", "software engineer", "3rd year"),
           (2,"urmila", "software engineer", "3rd year"),
            (3,"sapna", "software engineer", "3rd year"),
             (4,"zainab", "software engineer", "3rd year"),
              (5,"sejal", "software engineer", "3rd year")]
df=pd.DataFrame(stud_data,columns=["id", "name", "dept", "year"])
print(df)
print(type(df))
df.to_excel("output.xlsx")
