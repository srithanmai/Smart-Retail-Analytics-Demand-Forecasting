
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Retail Demand Forecasting",
    page_icon="📊",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    data = pd.read_csv("data/final_daily_demand.csv")
    data["Date"] = pd.to_datetime(data["Date"])
    return data

df = load_data()

# Dashboard title
st.title("📊 Smart Retail Analytics & Demand Forecasting")
st.write(
    "Explore historical product demand and retail sales patterns."
)

# Sidebar
st.sidebar.header("Dashboard Filters")

products = sorted(df["StockCode"].astype(str).unique())

selected_product = st.sidebar.selectbox(
    "Select a Product",
    products
)

# Filter data
product_data = df[
    df["StockCode"].astype(str) == selected_product
].sort_values("Date")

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

# Demand chart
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

# Dataset preview
st.subheader("Historical Demand Data")

st.dataframe(
    product_data.tail(20),
    use_container_width=True
)
