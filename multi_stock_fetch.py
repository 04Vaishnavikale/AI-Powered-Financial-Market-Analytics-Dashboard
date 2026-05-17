import yfinance as yf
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

# Stocks list
stocks = {
    "RELIANCE": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "INFOSYS": "INFY.NS",
    "HDFCBANK": "HDFCBANK.NS"
}

for stock_name, ticker in stocks.items():

    print(f"Fetching {stock_name} data...")

    stock = yf.Ticker(ticker)

    df = stock.history(period="3mo")

    df.reset_index(inplace=True)

    # Rename columns
    df = df.rename(columns={
        "Date": "trade_date",
        "Open": "open_price",
        "High": "high_price",
        "Low": "low_price",
        "Close": "close_price",
        "Volume": "volume"
    })

    # Keep required columns
    df = df[
        [
            "trade_date",
            "open_price",
            "high_price",
            "low_price",
            "close_price",
            "volume"
        ]
    ]

    # Add stock name
    df["stock_name"] = stock_name

    # Insert into database
    df.to_sql(
        "market_prices",
        engine,
        if_exists="append",
        index=False
    )

    print(f"{stock_name} inserted successfully!")

print("All stocks inserted.")