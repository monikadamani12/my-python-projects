"""1WorkingwithTimeSeries"""
# DatesandtimesinPython
# from datetime import datetime
# from dateutil import parser
# # Creatingdatetimeobjects
# dt=datetime(year=2015,month=7,day=4)
# print(dt)
# date=parser.parse("10th of september,2004")
# print(date.strftime('%A')) #Saturday
# #NumPydatetime64
import numpy as np 
# date=np.array('2015-07-04',dtype=np.datetime64)
# print(date+np.arange(12))

# PandasTimestamp
import pandas as pd 
# date=pd.to_datetime("4th of July,2015")
# print(date) #Timestamp('2015-07-0400:00:00')
# print(date+pd.to_timedelta(np.arange(12), 'D'))

# # DatetimeIndex

# index=pd.DatetimeIndex(['2014-07-04', '2014-08-04', '2015-07-04', '2015-08-04'])
# data=pd.Series([0,1,2,3], index=index)
# print(data['2014-07-04':'2015-07-04']) #Dateslicing
# print(data['2015']) #Year-basedindexing
# # Dateranges
# print(pd.date_range('2015-07-03', '2015-07-10'))
# print(pd.date_range('2015-07-03',periods=8))
# print(pd.date_range('2015-07-03', periods=8, freq='h'))

# # Periodsandtimedeltas
# print(pd.period_range('2015-07',periods=8,freq='M'))
# print(pd.timedelta_range(0,periods=10,freq='h'))
# Frequencies
from pandas.tseries.offsets import BDay
print(pd.date_range('2015-07-01',periods=5, freq=BDay())) #Businessdays
# Resampling
from pandas_datareader import data
goog=data.DataReader('GOOG', start='2004',end='2016', data_source='google')
goog=goog['Close']