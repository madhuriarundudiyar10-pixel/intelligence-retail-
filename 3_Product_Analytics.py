
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📈 Executive Dashboard")

orders = pd.read_excel(
    "data/retail_intelligence_capstone_dataset.xlsx",
    sheet_name="Orders"
)

revenue = orders['Sales_Amount'].sum()
profit = orders['Profit'].sum()

col1, col2 = st.columns(2)

col1.metric("Revenue", f"₹{revenue:,.0f}")
col2.metric("Profit", f"₹{profit:,.0f}")

fig = px.bar(
    orders.groupby('Category')['Sales_Amount'].sum().reset_index(),
    x='Category',
    y='Sales_Amount',
    color='Category'
)

st.plotly_chart(fig, use_container_width=True)
