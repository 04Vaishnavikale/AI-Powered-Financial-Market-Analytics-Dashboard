import pandas as pd
from sqlalchemy import create_engine

print("Reading CSV...")

df = pd.read_csv("data/sample_market_data_60_days.csv")

print(df.head())
print("Total rows:", len(df))

username = "postgres"
password = "admin123"
host = "localhost"
port = "5432"
database = "market_data_db"

print("Connecting to PostgreSQL...")

engine = create_engine(
    f"postgresql://{username}:{password}@{host}:{port}/{database}"
)

print("Inserting data...")

df.to_sql(
    "market_prices",
    engine,
    if_exists="append",
    index=False
)

print("Data inserted successfully!")