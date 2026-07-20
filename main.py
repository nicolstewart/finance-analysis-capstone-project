"""
Finance Capstone Project

Purpose: Exploratory analysis of major US bank stocks from 2006-2016
"""


#=======================================================================================
# Imports
#=======================================================================================
import yfinance as yf
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import datetime

# Set style
sns.set_style("whitegrid")

#=======================================================================================
# Dates
#=======================================================================================
start = datetime.datetime(2006, 1, 1)
end = datetime.datetime(2016, 1, 1)


#=======================================================================================
# Download bank stock data
#=======================================================================================
# Bank of America
BAC = yf.download("BAC", start=start, end=end, multi_level_index=False)
# CitiGroup
C = yf.download("C", start=start, end=end, multi_level_index=False)
# Goldman Sachs
GS = yf.download("GS", start=start, end=end, multi_level_index=False)
# JPMorgan Chase
JPM = yf.download("JPM", start=start, end=end, multi_level_index=False)
# Morgan Stanley
MS = yf.download("MS", start=start, end=end, multi_level_index=False)
# Wells Fargo
WFC = yf.download("WFC", start=start, end=end, multi_level_index=False)


# Creating a list of the ticker symbols
tickers = ["BAC", "C", "GS", "JPM", "MS", "WFC"]

# Concatenating the bank dataframes together to a single data frame
bank_stocks = pd.concat([BAC, C, GS, JPM, MS, WFC], axis=1, keys=tickers)

# Getting column name levels
bank_stocks.columns.names = ["Bank Ticker", "Stock Info"]
print(bank_stocks.head())

#=======================================================================================
# Exploratory Data Analysis
#=======================================================================================
print(bank_stocks.xs(
        key="Close",
        axis=1,
        level="Stock Info").max())

# Creating new empty data frame - this contains the returns for each bank's stock
returns = pd.DataFrame()

# Creating the returns column  by using a loop
for tick in tickers:
    returns[tick + "Return"] = bank_stocks[tick].Close.pct_change()

print(returns.head())

# Creating a pairplot
sns.pairplot(returns.dropna())
plt.suptitle("Pairwise Relationships of Daily Stock Returns (2006-2016", y=1.02)
plt.show()

# Finding worst and best day returns of each bank
print("=" * 60)
print("Worst Daily Returns for Each Bank (2006-2016)")
print("=" * 60)
print(returns.idxmin())

print()

print("=" * 60)
print("Best Single Day Gain for Each Bank (2006–2016)")
print("=" * 60)
print(returns.idxmax())

# Standard deviation of returns
print("=" * 60)
print("Standard Deviation of Returns")
print("=" * 60)
print(returns.std())

