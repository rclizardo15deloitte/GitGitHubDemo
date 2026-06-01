import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import yfinance as yf

# stock ticker
ticker = "PHI" # PLDT

stockdata = yf.download(ticker, start="2020-01-01", end="2027-06-01" )

# check data
print(stockdata.head()) # its correct

# plot closing price
plt.figure(figsize=(12, 6))
plt.plot(stockdata.index, stockdata["Close"], label="Close Price")

plt.title(f"{ticker} Stock Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.grid(True)

plt.show()


