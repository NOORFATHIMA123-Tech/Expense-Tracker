import streamlit as st
from analyze import fetch_frame, kpis
from budget import check_budget
from ingest import read_bank_csv, upsert_transactions

st.set_page_config(page_title="Personal Expense Tracker", layout="wide")
st.title("💸 Personal Expense Tracker")

# Load data
df = fetch_frame()

# ✅ Check if database is empty
if df is None or df.empty:
    st.warning("⚠ No transactions found in database.")
    st.info("Please run ingest.py first or upload a CSV.")
    st.stop()

# Month selector
months = sorted(df["month"].unique())

if not months:
    st.warning("No transitions found.please uplod CSV.")
    st.stop()
    
m = st.selectbox("Month", months[::-1])

# Filter month
dff = df[df["month"] == m]

# KPIs
k = kpis(dff)

if k is None:
    st.error("No KPI data available")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Total Spend", f"₹{k['total_spend']:.0f}")
c2.metric("Income", f"₹{k['income']:.0f}")
c3.metric("Savings", f"₹{k['savings']:.0f}")

st.subheader("Category Spend")
st.bar_chart(
    (-dff[dff.amount < 0]
     .groupby("category")["amount"]
     .sum())
)

st.subheader("Monthly Trend")
st.line_chart(
    (-df[df.amount < 0]
     .groupby("month")["amount"]
     .sum())
)

st.subheader("Budget Check")
st.dataframe(check_budget(m))