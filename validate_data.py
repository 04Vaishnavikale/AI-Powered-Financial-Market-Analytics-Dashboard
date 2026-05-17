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

print("Fetching market data...")

# Load data from PostgreSQL
query = "SELECT * FROM market_prices"

df = pd.read_sql(query, engine)

print(df.head())

print("\nStarting validation...\n")

# 1. Missing values
missing_values = df.isnull().sum()

print("Missing Values:")
print(missing_values)

# 2. Negative prices
negative_prices = df[
    (df["open_price"] <= 0) |
    (df["high_price"] <= 0) |
    (df["low_price"] <= 0) |
    (df["close_price"] <= 0)
]

print("\nNegative Price Records:")
print(negative_prices)

# 3. Duplicate records
duplicates = df[df.duplicated(subset=["trade_date"])]

print("\nDuplicate Records:")
print(duplicates)

# 4. Invalid volume
invalid_volume = df[df["volume"] <= 0]

print("\nInvalid Volume Records:")
print(invalid_volume)

print("\nValidation Completed!")