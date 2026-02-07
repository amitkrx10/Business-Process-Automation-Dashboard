import streamlit as st
import sqlite3
import pandas as pd

st.title("📊 Business Expense Automation Dashboard")

conn = sqlite3.connect("expenses.db")
df = pd.read_sql("SELECT * FROM expenses", conn)

st.subheader("Expense Data")
st.dataframe(df)

st.subheader("Total Expense by Department")
dept_summary = df.groupby("department")["amount"].sum()
st.bar_chart(dept_summary)

st.subheader("Total Expense by Category")
cat_summary = df.groupby("category")["amount"].sum()
st.bar_chart(cat_summary)

conn.close()
