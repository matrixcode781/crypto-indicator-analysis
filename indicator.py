#indicator.py
#Calculate Relative Strength Index (RSI)

import pandas as pd

def calculate_rsi(prices, windows=14):
  """
  Calculates the Relative Strength Index (RSI) for a given price series.
  Formula: RSI = 100 - (100 / (1+RS))
  Where RS = Average Gain / Average Loss over the window period.
  """
  delta = prices.diff()
  gain = (delta.where(delta > 0,0)).rolling(window=window).mean()
  loss = (-delta.where(delta < 0,0)).rolling(window=window).mean()
  rs = gain / loss
  rsi = 100 - (100 / (1 + rs))
  return rsi
