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
print("=" * 60)
print("Finance Capstone Project")
print("=" * 60)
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
plt.suptitle("Pairwise Relationships of Daily Stock Returns (2006-2016)", y=1.02)
plt.show()

#=======================================================================================
# Summary Statistics
#=======================================================================================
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

#=======================================================================================
# Visualisations
#=======================================================================================

# Dist plot of Morgan Stanley 2015 returns:
plt.figure(figsize=(10, 6))

sns.histplot(
    returns.loc["2015-01-01":"2015-12-31", "MSReturn"].dropna(),
    bins=100,
    color="green",
    kde=True
)

plt.title("Distribution of Morgan Stanley Daily Returns (2015)")
plt.xlabel("Daily Return")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("images/distribution_ms_2015.png", dpi=300)
plt.show()

# Dist plot of CitiGroup 2008 returns:
plt.figure(figsize=(10, 6))

sns.histplot(
    returns.loc["2008-01-01":"2008-12-31", "CReturn"].dropna(),
    bins=100,
    color="red",
    kde=True
)

plt.title("Distribution of CitiGroup Daily Returns (2008)")
plt.xlabel("Daily Return")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("images/distribution_citigroup_2008.png", dpi=300)
plt.show()

# ===============================================================================
# Closing Stock Prices (2006–2016)
# ===============================================================================

plt.figure(figsize=(12, 6))

for tick in tickers:
    bank_stocks[tick]["Close"].plot(label=tick)

plt.title("Closing Stock Prices of Major US Banks (2006–2016)")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")
plt.legend(title="Bank")
plt.tight_layout()
plt.savefig("images/closing_stock_prices.png", dpi=300)
plt.show()

# ===============================================================================
# Analysing Moving Averages
# ===============================================================================

plt.figure(figsize=(12, 6))

close_2008 = BAC.loc["2008-01-01":"2009-01-01", "Close"]

close_2008.rolling(window=30).mean().plot(
    label="30-Day Moving Average",
    linewidth=2
)

close_2008.plot(
    label="Daily Closing Price",
    linewidth=1
)

plt.title("Bank of America Closing Price vs 30-Day Moving Average (2008)")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")
plt.legend()
plt.tight_layout()
plt.savefig("images/moving_average_bac.png", dpi=300)
plt.show()


# ===============================================================================
# Correlation Heatmap of Closing Prices
# ===============================================================================

plt.figure(figsize=(8, 6))

sns.heatmap(
    bank_stocks.xs(key="Close", axis=1, level="Stock Info").corr(),
    annot=True,
    cmap="coolwarm",
    linewidths=0.5
)

plt.title("Correlation Between Bank Stock Closing Prices (2006–2016)")
plt.tight_layout()
plt.savefig("images/correlation_heatmap.png", dpi=300)
plt.show()



