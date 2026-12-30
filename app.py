import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="InsightIQ", layout="wide")

@st.cache_data
def load():
    return pd.read_csv("data/sales_clean.csv", parse_dates=["Date"])

df = load()
st.title("InsightIQ: Sales Overview")

# CSV upload
uploaded = st.sidebar.file_uploader("Upload sales CSV", type="csv")
if uploaded:
    df = pd.read_csv(uploaded)
    needed = {"order_id", "customer_unique_id", "Date", "Category", "Region", "price"}
    if not needed.issubset(df.columns):
        st.error("CSV needs these columns: " + ", ".join(sorted(needed)))
        st.stop()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["Date", "Category", "Region", "price"])

# Filters
region = st.sidebar.pills("Region", sorted(df["Region"].unique()), selection_mode="multi")
category = st.sidebar.multiselect("Category (empty = all)", sorted(df["Category"].unique()))
if region:
    df = df[df["Region"].isin(region)]
if category:
    df = df[df["Category"].isin(category)]
if df.empty:
    st.warning("No data for this selection.")
    st.stop()

# CSV export
st.sidebar.download_button(
    "Download filtered CSV",
    df.to_csv(index=False),
    "insightiq_filtered.csv",
    "text/csv",
)

# KPIs
revenue = df["price"].sum()
orders = df["order_id"].nunique()
per_customer = df.groupby("customer_unique_id")["order_id"].nunique()

a, b, c, d = st.columns(4)
a.metric("Revenue", f"R$ {revenue / 1e6:,.2f}M")
b.metric("Orders", f"{orders:,}")
c.metric("Customers", f"{len(per_customer):,}")
d.metric("Repeat customers", f"{(per_customer > 1).mean():.1%}")

# Monthly trend
monthly = df.groupby(df["Date"].dt.to_period("M").astype(str))["price"].sum().reset_index()
if not uploaded:
    monthly = monthly[monthly["Date"].between("2017-01", "2018-08")]
st.plotly_chart(px.line(monthly, x="Date", y="price", markers=True, title="Monthly sales trend"))
if not uploaded:
    st.caption("Chart shows January 2017 to August 2018, the complete months.")

# Category and region
left, right = st.columns(2)
top = df.groupby("Category")["price"].sum().nlargest(10).reset_index()
left.plotly_chart(px.bar(top, x="Category", y="price", title="Top 10 categories"))
reg = df.groupby("Region")["price"].sum().sort_values(ascending=False).reset_index()
right.plotly_chart(px.bar(reg, x="Region", y="price", title="Region sales"))