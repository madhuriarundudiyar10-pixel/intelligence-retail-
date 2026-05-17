
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("👥 Customer Intelligence")

customers = pd.read_excel(
    "data/retail_intelligence_capstone_dataset.xlsx",
    sheet_name="Customers"
)

fig = px.pie(customers, names='Income_Level')

st.plotly_chart(fig, use_container_width=True)
