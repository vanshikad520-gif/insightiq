import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="InsightIQ", layout="wide")

@st.cache_data
def load():
    return pd.read_csv("data/sales_clean.csv", parse_dates=["Date"])

df = load()
st.title("InsightIQ: Sales Overview")
region = st.sidebar.multiselect("Region", sorted(df["Region"].unique()))
category = st.sidebar.multiselect("Category", sorted(df["Category"].unique()))
if region:
    df = df[df["Region"].isin(region)]
if category:
    df = df[df["Category"].isin(category)]
if df.empty:
    st.warning("No data for this selection.")
    st.stop()

revenue = df["price"].sum()
orders = df["order_id"].nunique()
per_customer = df.groupby("customer_unique_id")["order_id"].nunique()

a, b, c, d = st.columns(4)
a.metric("Revenue", f"R$ {revenue / 1e6:,.2f}M")
b.metric("Orders", f"{orders:,}")
c.metric("Customers", f"{len(per_customer):,}")
d.metric("Repeat customers", f"{(per_customer > 1).mean():.1%}")

monthly = df.groupby(df["Date"].dt.to_period("M").astype(str))["price"].sum().reset_index()
monthly = monthly[monthly["Date"].between("2017-01", "2018-08")]
st.plotly_chart(px.line(monthly, x="Date", y="price", markers=True, title="Monthly sales trend"))
st.caption("Chart shows January 2017 to August 2018, the complete months.")

left, right = st.columns(2)
top = df.groupby("Category")["price"].sum().nlargest(10).reset_index()
left.plotly_chart(px.bar(top, x="Category", y="price", title="Top 10 categories"))
reg = df.groupby("Region")["price"].sum().sort_values(ascending=False).reset_index()
right.plotly_chart(px.bar(reg, x="Region", y="price", title="Region sales"))
