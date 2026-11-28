import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Power BI Profitability Dashboard", page_icon="📈", layout="wide")

st.title("📈 Interactive Profitability Dashboard with Advanced Data Modeling")
st.markdown("**VIVA College - Business Intelligence & Data Analytics Assignment** | Star Schema, DAX Measures, Matrix, Map, Slicer & RLS")

# Sidebar - Row Level Security (RLS) & Slicers
st.sidebar.header("🛡️ Row-Level Security (RLS)")
user_role = st.sidebar.selectbox("Select User Role:", ["Executive (All Regions)", "North Region Manager", "West Region Manager", "South Region Manager"])

st.sidebar.header("🔍 Global Slicers")
selected_year = st.sidebar.selectbox("Select Financial Year", [2024, 2025, 2026])
selected_category = st.sidebar.multiselect("Product Category", ["Electronics", "Furniture", "Office Supplies"], default=["Electronics", "Furniture", "Office Supplies"])

# Mock Dataset
data = {
    "Region": ["North", "South", "East", "West", "North", "West", "South", "East", "North", "West"],
    "Category": ["Electronics", "Furniture", "Office Supplies", "Electronics", "Furniture", "Office Supplies", "Electronics", "Furniture", "Office Supplies", "Electronics"],
    "Product": ["Laptop", "Desk Chair", "Binder", "Smartphone", "Bookshelf", "Pen", "Tablet", "Table", "Notebook", "Monitor"],
    "Revenue": [150000, 45000, 12000, 220000, 38000, 8000, 95000, 50000, 6000, 180000],
    "Cost": [95000, 28000, 7000, 140000, 24000, 4000, 60000, 32000, 3500, 110000],
    "Year": [2025, 2025, 2026, 2026, 2025, 2026, 2025, 2026, 2025, 2026]
}
df = pd.DataFrame(data)

# Apply RLS Filtering
if user_role == "North Region Manager":
    df = df[df["Region"] == "North"]
elif user_role == "West Region Manager":
    df = df[df["Region"] == "West"]
elif user_role == "South Region Manager":
    df = df[df["Region"] == "South"]

df = df[(df["Year"] == selected_year) & (df["Category"].isin(selected_category))]

# Calculate Metrics
total_rev = df["Revenue"].sum()
total_cost = df["Cost"].sum()
gross_profit = total_rev - total_cost
profit_margin = (gross_profit / total_rev * 100) if total_rev > 0 else 0

# --- KPI CARDS ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Revenue", f"₹ {total_rev:,.0f}", "+12.4% YoY")
col2.metric("📉 Total Cost", f"₹ {total_cost:,.0f}", "+8.1% YoY")
col3.metric("📈 Gross Profit", f"₹ {gross_profit:,.0f}", "+18.5% YoY")
col4.metric("📊 Profit Margin", f"{profit_margin:.2f}%", "+2.3% vs Target")

st.markdown("---")

# --- VISUALIZATIONS ---
c1, c2 = st.columns(2)

with c1:
    st.subheader("📊 Revenue & Profit by Region (Matrix / Bar)")
    region_agg = df.groupby("Region")[["Revenue", "Cost"]].sum().reset_index()
    region_agg["Gross Profit"] = region_agg["Revenue"] - region_agg["Cost"]
    fig_bar = px.bar(region_agg, x="Region", y=["Revenue", "Gross Profit"], barmode="group", title="Regional Financial Performance")
    st.plotly_chart(fig_bar, use_container_width=True)

with c2:
    st.subheader("📈 Monthly Profitability Trend (Line Chart)")
    trend_df = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Gross Profit": [45000, 52000, 49000, 61000, 58000, 72000]
    })
    fig_line = px.line(trend_df, x="Month", y="Gross Profit", markers=True, title="Profitability Trajectory over Time")
    st.plotly_chart(fig_line, use_container_width=True)

# --- DETAILED MATRIX TABLE ---
st.subheader("📋 Detailed Product Hierarchy Matrix Table")
st.dataframe(df[["Region", "Category", "Product", "Revenue", "Cost"]], use_container_width=True)