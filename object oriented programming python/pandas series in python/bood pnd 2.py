import pandas as pd 
import numpy as np
# Seriesfromdictionary
population_dict={'California':38332521, 'Texas':26448193,
'NewYork': 19651127, 'Florida':19552860,
'Illinois': 12882135}
population=pd.Series(population_dict)
print(population)
#Slicing the Series
# print(population['California':'Florida'])
# print(population['NewYork':'Florida'])
# print(population[:'Florida'])
print(population['Texas':])
