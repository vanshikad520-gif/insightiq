import pandas as pd

def read(name):
    return pd.read_csv(f"data/raw/{name}.csv")

orders = read("olist_orders_dataset")
items = read("olist_order_items_dataset")
customers = read("olist_customers_dataset")
products = read("olist_products_dataset")
names = read("product_category_name_translation")

REGIONS = {"North": "AC AP AM PA RO RR TO", "Northeast": "AL BA CE MA PB PE PI RN SE",
           "Central-West": "DF GO MT MS", "Southeast": "ES MG RJ SP", "South": "PR RS SC"}
STATE_REGION = {s: r for r, states in REGIONS.items() for s in states.split()}

df = (items.merge(orders, on="order_id", how="left")
           .merge(customers, on="customer_id", how="left")
           .merge(products, on="product_id", how="left")
           .merge(names, on="product_category_name", how="left"))
df = df[~df["order_status"].isin(["canceled", "unavailable"])].copy()
df["Date"] = pd.to_datetime(df["order_purchase_timestamp"]).dt.date
df["Region"] = df["customer_state"].map(STATE_REGION)
df["Category"] = df["product_category_name_english"].fillna("unknown")

keep = ["order_id", "customer_unique_id", "Date", "Category", "Region", "price"]
df[keep].to_csv("data/sales_clean.csv", index=False)
print("Saved", len(df), "rows")
