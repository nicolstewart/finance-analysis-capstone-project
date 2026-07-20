"""
Finance Capstone Project

Purpose: Exploratory analysis of major US bank stocks from 2006-2016
"""


#=======================================================================================
# Imports
#=======================================================================================
import yfinance as yf
import pandas as pd
import numpy as np
import datetime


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
#Morgan Stanley
MS = yf.download("MS", start=start, end=end, multi_level_index=False)
# Wells Fargo
WFC = yf.download("WFC", start=start, end=end, multi_level_index=False)


# creating a list of the ticker symbols
tickers = ["BAC", "C", "GS", "JPM", "MS", "WFC"]

# concatenating the bank dataframes together to a single data frame
bank_stocks = pd.concat([BAC, C, GS, JPM, MS, WFC], axis=1, keys=tickers)

# setting column name levels
bank_stocks.columns.names = ["Bank Ticker", "Stock Info"]
print(bank_stocks.head())