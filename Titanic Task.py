#!/usr/bin/env python
# coding: utf-8

import pandas as pd
from numpy import mean
#------------------------
#  Generation
#------------------------

dataFrame = pd.read_csv('titanic.csv')
def classifyAge(age):
    if age < 13.0:
        return 'Child'
    elif age >= 13.0 and age<=19.0:
        return 'Teen'
    elif age >= 20.0 and age<=59.0:
        return 'Adult'
    elif age >= 60.0:
        return 'Senior'
    else:
        return 'None'

#------------------------
#  Discovering Data From Head
#------------------------
headData = dataFrame.head()

#------------------------
#  Discovering Data From Tail 
#------------------------
tailData = dataFrame.tail()

#------------------------
#  Preview Data Describition
#------------------------
describedData = dataFrame.describe()

#------------------------
#  Preview Data Info
#------------------------
dataInfo = dataFrame.info()

#------------------------
#  Preview Data Shape
#------------------------
dataShape = dataFrame.shape

#------------------------
#  Preview Data Types
#------------------------

dataTypes = dataFrame.dtypes

#------------------------
#  Fill Empty Data in Age Section with Age Average
#------------------------
ageAverage = mean(dataFrame['age'])
dataFrame['age'] = dataFrame['age'].fillna(ageAverage)

#------------------------
#  Remove Empty Data in Faree Section
#------------------------
dataFrame = dataFrame.dropna(subset=['fare'])

#------------------------
#  Convert Sex Column to numeric
#------------------------
dataFrame['sex'] = dataFrame['sex'].replace(to_replace={'male':0,'female':1})

#------------------------
#  Add New Column Family Size
#------------------------
dataFrame['family_size'] = dataFrame['sibsp'] + dataFrame['parch'] + 1

#------------------------
#  Calculate Survived Percentage
#------------------------
Percentage = dataFrame['survived'].mean()  * 100

survivedPercentage = dataFrame['survived'][dataFrame['survived']==1].sum()

#------------------------
#  Calculate Survived Percentage Depend on Sex
#------------------------
survivedPercentageDependOnSex = dataFrame.groupby('sex')['survived'].mean() * 100

#------------------------
#  Calculate Survived Percentage Depend on pclass
#------------------------
survivedPercentageDependOnpclass = dataFrame.groupby('pclass')['survived'].mean() * 100

#------------------------
#  Average Survived Ages VS Dead
#------------------------
averageSurvivedAges = dataFrame['age'][dataFrame['survived'] == 1].mean()

#------------------------
#  Average Survived Ages VS Dead
#------------------------
averageDeadAges = dataFrame['age'][dataFrame['survived'] == 0].mean()

#------------------------
#  Most Five expensive Fare
#------------------------
sortFareData = dataFrame['fare'].sort_values()[::-1]
sortFareData.head()

#------------------------
#  Create Age Group
#------------------------
dataFrame['age_group'] = dataFrame['age'].apply(classifyAge)

#------------------------
#  Create Fare Per Person
#------------------------
dataFrame['fare_per_person'] = dataFrame['fare'] / dataFrame['family_size']

#------------------------
#  Highest Fare Paid 
#------------------------
heighestFare = dataFrame['fare'].max()

print('Summary Table')
print(f"{'Metric':<30}| {'Value':<30}")
print('-'*30+'|'+'-'*10)
print(f"{"Total Passengers":<30}| {len(dataFrame['name'])}")
print(f"{"Survival Rate":<30}| {Percentage}")
print(f"{"Avg Age (Survived)":<30}| {averageSurvivedAges}")
print(f"{"Avg Age (Not Survived)":<30}| {averageDeadAges}")
print(f"{"Highest Fare Paid ":<30}| {heighestFare}")
