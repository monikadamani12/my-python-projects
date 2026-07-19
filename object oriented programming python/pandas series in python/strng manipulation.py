"""String Manipulations in Pandas DataFrame
String manipulation refers to cleaning, transforming, and processing text data so it becomes suitable for analysis."""
import pandas as pd
import numpy as np

data = { 'Name': ['Lukas', 'Sofia', 'Hiroshi', 'Marta', 'Yannis', np.nan, 'Elena'],
         'City': ['Berlin', 'Madrid', 'Tokyo', 'Warsaw', 'Athens', 'Oslo', 'Lisbon'] }

df = pd.DataFrame(data)
print(df)
#Column Datatype in Pandas
print(df.astype('string'))
#String Operations in Pandas
#1. lower(): This method converts every character in the column to lowercase, ensuring consistent text formatting.
print(df['Name'].str.lower())
#2. upper(): This method transforms all characters in the column to uppercase for uniform, standardized text.
print(df['Name'].str.upper())
#3. strip(): This method removes unwanted leading and trailing spaces from each string to clean the data.
print(df['Name'].str.strip())
#5. len(): This method calculates and returns the character length of each string in the column.
print(df['Name'].str.len())
#6. cat(): This method concatenates all strings in the column into a single string using a chosen separator.
print(df['Name'].str.cat(sep=', '))
#7. get_dummies(): This method converts each unique string into a separate one-hot encoded column for modeling.
print(df['City'].str.get_dummies())
#8. startswith(): This method checks whether each string begins with the specified prefix.
print(df['Name'].str.startswith('E'))
#9. endswith(): This method checks whether each string ends with the specified suffix.
print(df['Name'].str.endswith('a'))
#10. replace(): This method replaces occurrences of a specific substring or pattern with a new value.
print(df['Name'].str.replace('Elena', 'Emily'))
#11. repeat(): This method duplicates each string a given number of times.
print(df['Name'].str.repeat(2))
#12. count(): This method counts how many times a specific substring or pattern appears in each string.
print(df['Name'].str.count('a'))
#13. find(): This method returns the index of the first occurrence of a pattern within each string.
print(df['Name'].str.find('a'))
#14. findall(): This method returns a list of all occurrences of a pattern found in each string.
print(df['Name'].str.findall('a'))
#15. islower(): This method checks whether all characters in each string are lowercase.
print(df['Name'].str.islower())
#16. isupper(): This method checks whether all characters in each string are uppercase.
print(df['Name'].str.isupper())
#17. isnumeric(): This method checks whether each string contains only numeric characters.
print(df['Name'].str.isnumeric())
#18. swapcase(): This method swaps uppercase letters to lowercase and lowercase letters to uppercase for each string.
print(df['Name'].str.swapcase())



























