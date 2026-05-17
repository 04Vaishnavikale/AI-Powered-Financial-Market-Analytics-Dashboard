import yfinance as yf

print("Program started...")

stock = yf.Ticker("RELIANCE.NS")

data = stock.history(period="1mo")

print(data)

print("Program finished.")