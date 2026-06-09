import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Data Cleaning & Reporting Automation",
    page_icon="🧹",
    layout="wide"
)

st.title("🧹 Data Cleaning & Reporting Automation")

df = pd.read_csv("SampleSuperstore.csv", encoding="latin1")

st.subheader("Original Dataset")
st.write(df.head())

# Cleaning Summary
rows_before = len(df)
duplicates = df.duplicated().sum()
missing_values = df.isnull().sum().sum()

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna("Unknown")

rows_after = len(df)

st.subheader("Cleaning Report")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Rows Before", rows_before)
col2.metric("Rows After", rows_after)
col3.metric("Duplicates Removed", duplicates)
col4.metric("Missing Values Found", missing_values)

st.markdown("---")

# Sales by Category
category_sales = (
    df.groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    title="Sales by Category"
)

st.plotly_chart(fig1, use_container_width=True)

# Profit by Region
region_profit = (
    df.groupby("Region")["Profit"]
    .sum()
    .reset_index()
)

fig2 = px.pie(
    region_profit,
    values="Profit",
    names="Region",
    title="Profit by Region"
)

st.plotly_chart(fig2, use_container_width=True)

st.subheader("Cleaned Dataset")
st.dataframe(df)

csv = df.to_csv(index=False)

st.download_button(
    label="📥 Download Cleaned Data",
    data=csv,
    file_name="cleaned_data.csv",
    mime="text/csv"
)

st.caption(
    "Created by Aditi Joshi | Thiranex Internship"
)