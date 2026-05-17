import pandas as pd
from sqlalchemy import create_engine

# Database connection
username = "postgres"
password = "admin123"
host = "localhost"
port = "5432"
database = "market_data_db"

engine = create_engine(
    f"postgresql://{username}:{password}@{host}:{port}/{database}"
)

print("Loading market data...")

query = """
SELECT *
FROM market_prices
WHERE close_price > 0
ORDER BY trade_date
"""

df = pd.read_sql(query, engine)

print(df.head())

# Daily Return
df["daily_return"] = df["close_price"].pct_change() * 100

# 5-Day Moving Average
df["moving_avg_5"] = df["close_price"].rolling(window=5).mean()

# Volatility (5-day rolling std)
df["volatility_5"] = df["daily_return"].rolling(window=5).std()

print("\nAnalytics Results:\n")

print(df[
    [
        "trade_date",
        "close_price",
        "daily_return",
        "moving_avg_5",
        "volatility_5"
    ]
].tail(10))