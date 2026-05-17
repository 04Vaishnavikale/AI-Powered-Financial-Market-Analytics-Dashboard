import pandas as pd
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Database connection
username = "postgres"
password = "admin123"
host = "localhost"
port = "5432"
database = "market_data_db"

engine = create_engine(
    f"postgresql://{username}:{password}@{host}:{port}/{database}"
)

print("Loading data...")

query = """
SELECT *
FROM market_prices
WHERE close_price > 0
AND stock_name = 'RELIANCE'
ORDER BY trade_date
"""

df = pd.read_sql(query, engine)

print(df.head())

# Features
X = df[
    [
        "open_price",
        "high_price",
        "low_price",
        "volume"
    ]
]

# Target
y = df["close_price"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training model...")

# Model
model = LinearRegression()

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Error
mae = mean_absolute_error(y_test, predictions)

print("\nModel Performance")
print("Mean Absolute Error:", round(mae, 2))

# Show predictions
results = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": predictions
})

print("\nPrediction Results:")
print(results.head(10))