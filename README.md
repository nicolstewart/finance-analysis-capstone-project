#  Finance Capstone Project

## Overview

This project explores the historical performance of six major U.S. bank stocks between **2006 and 2016** using Python. The analysis focuses on stock price trends, daily returns, volatility, moving averages, and correlations to better understand the behaviour of financial markets over time.

The project was completed as part of my Python learning journey and modernized using current Python libraries and best practices.

---

## Objectives

* Download historical stock market data using **yfinance**
* Explore and organize financial time series data with **Pandas**
* Calculate daily percentage returns
* Identify the best and worst trading days for each stock
* Measure stock volatility using standard deviation
* Visualize stock performance and relationships using **Matplotlib** and **Seaborn**
* Analyze moving averages and correlations between bank stocks

---

## Dataset

Historical daily stock data was downloaded using the **yfinance** library for the following banks:

* Bank of America (BAC)
* Citigroup (C)
* Goldman Sachs (GS)
* JPMorgan Chase (JPM)
* Morgan Stanley (MS)
* Wells Fargo (WFC)

**Analysis Period:** January 2006 – January 2016

---

## Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn
* yfinance

---

## Project Structure

```text
finance-capstone-project/
│
├── images/
│   ├── pairplot_returns.png
│   ├── distribution_ms_2015.png
│   ├── distribution_citigroup_2008.png
│   ├── closing_prices.png
│   ├── moving_average_bac.png
│   └── correlation_heatmap.png
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Analysis Performed

The project includes:

* Downloading historical stock price data
* Combining multiple datasets into a MultiIndex DataFrame
* Calculating daily percentage returns
* Identifying maximum closing prices
* Finding the best and worst daily returns
* Measuring return volatility
* Comparing stock performance over time
* Creating moving averages
* Correlation analysis of stock closing prices

---

## Visualizations

---

### Distribution of Morgan Stanley Daily Returns (2015)

![Morgan Stanley Distribution](images/distribution_ms_2015.png)

---

### Distribution of Citigroup Daily Returns (2008)

![Citigroup Distribution](images/distribution_citigroup_2008.png)

---

### Closing Prices of Major U.S. Banks

![Closing Prices](images/closing_prices.png)

---

### Bank of America 30-Day Moving Average

![Moving Average](images/moving_average_bac.png)

---

### Correlation Heatmap

![Correlation Heatmap](images/correlation_heatmap.png)

---

## Key Skills Demonstrated

* Time series data analysis
* Financial data analysis
* Data cleaning and preparation
* MultiIndex DataFrames
* Exploratory Data Analysis (EDA)
* Statistical analysis
* Data visualization
* Working with external APIs
* Writing clean, well-documented Python code
* Version control using Git and GitHub

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/finance-capstone-project.git
```

Navigate to the project folder:

```bash
cd finance-capstone-project
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

## Future Improvements

Potential extensions to this project include:

* Interactive dashboards using Plotly
* Risk-adjusted performance metrics (Sharpe Ratio)
* Portfolio optimization
* Forecasting using machine learning models
* Additional financial indicators and technical analysis

---
