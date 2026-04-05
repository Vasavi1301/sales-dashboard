import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

st.title("📊 Sales Analytics Dashboard")

# Load data
df = pd.read_csv("sales.csv")

# Convert date
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Sidebar filters
st.sidebar.header("🔍 Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

# Apply filters
filtered_df = df[(df['Region'].isin(region)) & (df['Category'].isin(category))]

# KPIs
total_sales = filtered_df['Sales'].sum()
col1 = st.columns(1)[0]
col1.metric("💰 Total Sales", f"{total_sales:.2f}")

# Charts
st.write("### Sales by Category")
st.bar_chart(filtered_df.groupby('Category')['Sales'].sum())

st.write("### Sales by Region")
st.bar_chart(filtered_df.groupby('Region')['Sales'].sum())

# Monthly trend
filtered_df['Month'] = filtered_df['Order Date'].dt.to_period('M')
monthly_sales = filtered_df.groupby('Month')['Sales'].sum()

st.write("### Monthly Sales Trend")
st.line_chart(monthly_sales)