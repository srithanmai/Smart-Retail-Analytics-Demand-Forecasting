
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

# Page configuration
st.set_page_config(
    page_title="Retail Demand Forecasting",
    page_icon="📊",
    layout="wide"
)

# Load historical dataset
@st.cache_data
def load_data():
    data = pd.read_csv("data/final_daily_demand.csv")
    data["Date"] = pd.to_datetime(data["Date"])
    return data


# Load trained machine learning model
@st.cache_resource
def load_model():
    model = joblib.load("models/random_forest_model.pkl")
    features = joblib.load("models/model_features.pkl")
    return model, features


df = load_data()
model, model_features = load_model()

# Dashboard title
st.title("📊 Smart Retail Analytics & Demand Forecasting")
st.write(
    "Explore historical product demand and predict future demand "
    "using Machine Learning."
)

# Sidebar
st.sidebar.header("Dashboard Filters")

products = sorted(df["StockCode"].astype(str).unique())

selected_product = st.sidebar.selectbox(
    "Select a Product",
    products
)

# Filter selected product
product_data = df[
    df["StockCode"].astype(str) == selected_product
].sort_values("Date").copy()

# KPI metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Demand",
        f"{product_data['Demand'].sum():,.0f}"
    )

with col2:
    st.metric(
        "Average Daily Demand",
        f"{product_data['Demand'].mean():.2f}"
    )

with col3:
    st.metric(
        "Days Analyzed",
        f"{len(product_data):,}"
    )

# Historical demand chart
st.subheader("Daily Product Demand")

fig = px.line(
    product_data,
    x="Date",
    y="Demand",
    title=f"Daily Demand for Product {selected_product}",
    labels={
        "Date": "Date",
        "Demand": "Quantity Sold"
    }
)

st.plotly_chart(fig, use_container_width=True)

# Historical data preview
st.subheader("Historical Demand Data")

st.dataframe(
    product_data.tail(20),
    use_container_width=True
)


# -----------------------------------
# 7-DAY MACHINE LEARNING FORECAST
# -----------------------------------

st.divider()

st.header("🔮 7-Day Demand Forecast")

st.write(
    "Predicting the next 7 days of product demand "
    "using the trained Random Forest model."
)


def generate_forecast(product_data, selected_product):

    history = product_data["Demand"].astype(float).tolist()

    last_date = product_data["Date"].max()

    forecast_results = []

    for i in range(1, 8):

        forecast_date = last_date + pd.Timedelta(days=i)

        # Create input features
        input_data = {
            "Previous_Day_Demand": history[-1],
            "Previous_7_Days_Demand": sum(history[-7:]) / len(history[-7:]),
            "Previous_30_Days_Demand": sum(history[-30:]) / len(history[-30:]),
            "Day": forecast_date.day,
            "Month": forecast_date.month,
            "DayOfWeek": forecast_date.dayofweek,
            "IsWeekend": int(forecast_date.dayofweek >= 5)
        }

        # Add product identification features
        for feature in model_features:
            if feature.startswith("Product_"):
                input_data[feature] = int(
                    feature == f"Product_{selected_product}"
                )

        # Arrange features in the exact training order
        input_df = pd.DataFrame(
            [input_data],
            columns=model_features
        )

        # Predict demand
        prediction = model.predict(input_df)[0]

        # Demand cannot be negative
        prediction = max(0, prediction)

        forecast_results.append({
            "Date": forecast_date,
            "Predicted_Demand": prediction
        })

        # Add prediction to history for the next forecast day
        history.append(prediction)

    return pd.DataFrame(forecast_results)


# Generate forecast
forecast_data = generate_forecast(
    product_data,
    selected_product
)

# Forecast chart
st.subheader("Predicted Demand for the Next 7 Days")

forecast_fig = px.line(
    forecast_data,
    x="Date",
    y="Predicted_Demand",
    markers=True,
    title=f"7-Day Demand Forecast for Product {selected_product}",
    labels={
        "Date": "Forecast Date",
        "Predicted_Demand": "Predicted Quantity"
    }
)

st.plotly_chart(
    forecast_fig,
    use_container_width=True
)

# Forecast metrics
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Predicted Demand",
        f"{forecast_data['Predicted_Demand'].sum():,.2f}"
    )

with col2:
    st.metric(
        "Average Predicted Daily Demand",
        f"{forecast_data['Predicted_Demand'].mean():,.2f}"
    )

# Forecast table
st.subheader("Forecast Results")

st.dataframe(
    forecast_data,
    use_container_width=True
)
