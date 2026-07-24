
# ------------------------
# Imports
# ------------------------

import numpy as np
import pandas as pd

import matplotlib.pyplot as plt
# import seaborn as sns

# import plotly.express as px
# import plotly.graph_objects as go

# from sklearn.model_selection import train_test_split
# from sklearn.preprocessing import LabelEncoder, OneHotEncoder, StandardScaler, MinMaxScaler
# from sklearn.metrics import *

plt.style.use("ggplot")

# Egypt Inflation Rate (Consumer Prices, Annual %)
# Source: World Bank - World Development Indicators
years = list(range(2010, 2025))
inflation = [10.1, 10.4, 7.1, 9.4, 10.1, 10.4, 13.8, 29.5, 14.4, 9.2, 5.7, 4.5, 13.9, 33.9, 33.0]

# Egypt GDP Per Capita (Current US$)
gdp_per_capita = [2797, 2971, 3130, 3197, 3376, 3616, 3478, 2410, 2549, 3019, 3586, 3698, 4295, 3824, 3800]

# Egypt Population (Millions)
population = [81.1, 82.5, 84.0, 85.5, 87.0, 88.5, 90.2, 92.0, 94.0, 96.0, 98.2, 100.4, 102.7, 105.0, 107.3]

# USD to EGP Exchange Rate (Yearly Average)
usd_to_egp = [5.62, 5.93, 6.06, 6.89, 7.15, 7.83, 8.88, 17.78, 17.89, 16.81, 15.76, 15.64, 19.17, 30.94, 49.50]

# Food Price Index (Base 2010 = 100) - FAO Data
food_index = [100, 108, 115, 122, 131, 140, 155, 195, 210, 225, 240, 255, 310, 420, 510]

# Fuel Price Index (Base 2010 = 100)
fuel_index = [100, 115, 125, 135, 145, 130, 120, 155, 180, 200, 195, 210, 280, 380, 450]

#----------------------
# Data Preparation
#----------------------
analysisDataFrame = pd.DataFrame({"years":years,
                      "inflation":inflation,
                        "gdp_per_capita":gdp_per_capita,
                        "population":population,
                          "usd_to_egp":usd_to_egp,
                            "food_index":food_index, 
                            "fuel_index":fuel_index})
print("Data Frame Shape:", analysisDataFrame.head)
#----------------------
# Calculate Real Income
#----------------------
## To calculate real incode use this equation = gdp_per_capita / (inflation / 100 + 1)
gdp_per_capitaSum = analysisDataFrame["gdp_per_capita"]
# print("gdp_per_capitaSum",gdp_per_capitaSum)
inflationSum = analysisDataFrame["inflation"] / 100 + 1
realIncome = gdp_per_capitaSum / inflationSum
print("real income", realIncome)
#----------------------
# Calculate purchasing power
#----------------------
## To calculate purchasing power use this equation = gdp_per_capita * (100 / inflation) / usd_to_egp
purchasing_power = gdp_per_capitaSum * (100 / analysisDataFrame["inflation"]) / analysisDataFrame["usd_to_egp"]
print("purchasing_power", purchasing_power)
#----------------------
# Calculate cost of living index
#----------------------
## To calculate cost of living index use this equation = (food_index + fuel_index) / 2
cost_of_living_index = (analysisDataFrame["food_index"] + analysisDataFrame["fuel_index"]) / 2
print("cost of living index", cost_of_living_index)

#----------------------
# Exploratory Analysis
#----------------------
plt.plot(gdp_per_capita , inflation)
plt.title("inflation per capitay")
plt.xlabel("GDP per Capitay")
plt.ylabel("Inflation Rate")
plt.show()

## Check If There is correlation between inflation and gdp_per_capita
plt.scatter(food_index , inflation)
plt.title("inflation per capitay")
plt.xlabel("GDP per Capitay")
plt.ylabel("Inflation Rate")
plt.show()

## Bar graph to draw population growth rate per year
plt.pie(population, labels=years, autopct='%1.1f%%', startangle=90)
plt.title("population growth rate per year")
plt.show()

# ------------------------
# Correlation Matrix
# ------------------------

numeric_df = analysisDataFrame.select_dtypes(include="number")

corr = np.corrcoef(numeric_df, rowvar=False)

corr_df = pd.DataFrame(
    corr,
    index=numeric_df.columns,
    columns=numeric_df.columns
)

print('Correlation Matrix: ', corr_df)

# ------------------------
# Standard Deviaton Between inflation and volatility
# ------------------------
standard_deviation = np.std(analysisDataFrame["inflation"],axis=0)
print("Standard Deviation Between inflation and volatility: ", standard_deviation)