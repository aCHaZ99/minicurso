import yfinance as yf
import pandas as pd

df = yf.download(
    "SPY",
    period="10y",
    interval="1d",
    auto_adjust=False,
    progress=False
)

df = df.reset_index()

df = df[[
    "Date",
    "Open",
    "High",
    "Low",
    "Close",
    "Adj Close",
    "Volume"
]]

df.to_csv("SPY_Daily.csv", index=False)

print(df.tail())
