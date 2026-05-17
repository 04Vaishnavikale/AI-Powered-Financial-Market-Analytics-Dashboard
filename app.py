import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Page config
st.set_page_config(
    page_title="Market Analytics Dashboard",
    layout="wide"
)

# Title
st.title("📈 AI-Powered Financial Market Analytics Dashboard")

# Sidebar
st.sidebar.header("Dashboard Controls")

# Database connection
username = "postgres"
password = "admin123"
host = "localhost"
port = "5432"
database = "market_data_db"

engine = create_engine(
    f"postgresql://{username}:{password}@{host}:{port}/{database}"
)

# Load data
query = """
SELECT *
FROM market_prices
WHERE close_price > 0
ORDER BY trade_date
"""

df = pd.read_sql(query, engine)

# Analytics
df["daily_return"] = df["close_price"].pct_change() * 100
df["moving_avg_5"] = df["close_price"].rolling(window=5).mean()

# Sidebar filters
selected_days = st.sidebar.slider(
    "Select Number of Days",
    min_value=10,
    max_value=len(df),
    value=30
)

filtered_df = df.tail(selected_days)

# KPI SECTION
st.subheader("Market Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average Close Price",
        round(filtered_df["close_price"].mean(), 2)
    )

with col2:
    st.metric(
        "Highest Close Price",
        round(filtered_df["close_price"].max(), 2)
    )

with col3:
    st.metric(
        "Lowest Close Price",
        round(filtered_df["close_price"].min(), 2)
    )

# Charts Section
col4, col5 = st.columns(2)

with col4:

    st.subheader("Close Price Trend")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        filtered_df["trade_date"],
        filtered_df["close_price"]
    )

    ax.set_xlabel("Date")
    ax.set_ylabel("Close Price")

    st.pyplot(fig)

with col5:

    st.subheader("5-Day Moving Average")

    fig2, ax2 = plt.subplots(figsize=(8, 4))

    ax2.plot(
        filtered_df["trade_date"],
        filtered_df["close_price"],
        label="Close Price"
    )

    ax2.plot(
        filtered_df["trade_date"],
        filtered_df["moving_avg_5"],
        label="5-Day MA"
    )

    ax2.legend()

    st.pyplot(fig2)

    # =========================
# CANDLESTICK CHART
# =========================

st.subheader("Candlestick Chart")

fig3 = go.Figure(data=[
    go.Candlestick(
        x=filtered_df["trade_date"],
        open=filtered_df["open_price"],
        high=filtered_df["high_price"],
        low=filtered_df["low_price"],
        close=filtered_df["close_price"]
    )
])

fig3.update_layout(
    xaxis_title="Date",
    yaxis_title="Price",
    height=600
)

st.plotly_chart(fig3, use_container_width=True)

# =========================
# MACHINE LEARNING SECTION
# =========================

st.subheader("AI Stock Price Prediction")

# Features
X = filtered_df[
    [
        "open_price",
        "high_price",
        "low_price",
        "volume"
    ]
]

# Target
y = filtered_df["close_price"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LinearRegression()

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Error
mae = mean_absolute_error(y_test, predictions)

st.metric(
    "Model Mean Absolute Error",
    round(mae, 2)
)

# Prediction dataframe
prediction_df = pd.DataFrame({
    "Actual Price": y_test.values,
    "Predicted Price": predictions
})

st.write(prediction_df.head(10))

# Prediction chart
fig4, ax4 = plt.subplots(figsize=(10, 5))

ax4.plot(
    y_test.values,
    label="Actual Price"
)

ax4.plot(
    predictions,
    label="Predicted Price"
)

ax4.legend()

st.pyplot(fig4)

# =========================
# RISK ANALYTICS SECTION
# =========================

st.subheader("Risk Analytics")

# Daily return
filtered_df["daily_return"] = (
    filtered_df["close_price"].pct_change()
)

# Volatility
volatility = filtered_df["daily_return"].std()

# Sharpe Ratio
sharpe_ratio = (
    filtered_df["daily_return"].mean()
    / volatility
)

# Maximum Drawdown
rolling_max = filtered_df["close_price"].cummax()

drawdown = (
    filtered_df["close_price"]
    - rolling_max
) / rolling_max

max_drawdown = drawdown.min()

# Metrics
col6, col7, col8 = st.columns(3)

with col6:
    st.metric(
        "Volatility",
        round(volatility, 4)
    )

with col7:
    st.metric(
        "Sharpe Ratio",
        round(sharpe_ratio, 4)
    )

with col8:
    st.metric(
        "Max Drawdown",
        round(max_drawdown, 4)
    )

# Drawdown chart
st.subheader("Drawdown Analysis")

fig5, ax5 = plt.subplots(figsize=(10, 5))

ax5.plot(
    filtered_df["trade_date"],
    drawdown
)

ax5.set_title("Portfolio Drawdown")

st.pyplot(fig5)

# Daily Returns
st.subheader("Daily Returns")

st.line_chart(filtered_df["daily_return"])

# Data Table
st.subheader("Market Data Table")

st.dataframe(filtered_df)

# Download button
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Data as CSV",
    data=csv,
    file_name="market_data.csv",
    mime="text/csv"
)

st.success("Dashboard Loaded Successfully!")

st.markdown("---")
st.caption("Developed using Python, PostgreSQL, Streamlit, and Machine Learning")