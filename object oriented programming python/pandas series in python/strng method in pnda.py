import pandas as pd
sports = pd.Series(['Virat', 'azam', 'fiNch', 'ShakiB', 'STOKES', 'KAne'])
print(sports)
#1.) DataFrame.upper() Convert each string to upper case. This method is useful when normalizing text data for consistency (e.g., converting names or categories to uppercase).
print("Upper Case:")
print(sports.str.upper())
#2.) DataFrame.lower() It converts all characters to lowercase and ensure consistency in text data.
print("Lower Case:")
print(sports.str.lower())
#3.) DataFrame.isupper() It returns boolean values based on whether each character present in the string is in upper case or not.
print("Checks whether string is in Upper Case:")
print(sports.str.isupper())
#4.) DataFrame.islower()It returns boolean values based on whether each character present in the string is in lowercase or not.
print("Checks whether string is in Lower Case:")
print(sports.str.islower())
#5.) DataFrame.len()This function returns the length of each string.
print("Length of strings:")
print(sports.str.len())
#.) DataFrame.startswith()It returns boolean values based on whether the string starts with a certain character sequence ot.
print("Checks whether string starts with certain substring:")
print(sports.str.startswith('a'))
#7.) DataFrame.split() This function helps to split the string by a certain character or symbols at once.
print("Splits string by character 'a':")
print(sports.str.split('a'))
#8.) DataFrame.find()This function finds the index of the occurrence of a certain character sequence.
print("Find the index of the searched character or substring:")
print(sports.str.find('a'))
#.) DataFrame.strip()It helps to remove the extra trailing spaces from the start and the end.
print("Remove extra space from the starting and the end of the string:")
print(sports.str.strip())
#10.) DataFrame.replace()This function helps to remove certain character sequence sometimes which are present in all the strings and is undesired.
print("Replace a particular substring by desired pattern:")
print(sports.str.replace('a', ''))


