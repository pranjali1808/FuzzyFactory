import pandas as pd

sessions = pd.read_csv("data/raw/website_sessions.csv")
orders = pd.read_csv("data/raw/orders.csv")
order_items = pd.read_csv("data/raw/order_items.csv")
products = pd.read_csv("data/raw/products.csv")

sessions.drop_duplicates(inplace=True)
orders.drop_duplicates(inplace=True)
order_items.drop_duplicates(inplace=True)

sessions["created_at"] = pd.to_datetime(sessions["created_at"])
orders["created_at"] = pd.to_datetime(orders["created_at"])

orders["revenue"] = orders["price_usd"]

sessions.to_csv("data/processed/sessions_clean.csv", index=False)
orders.to_csv("data/processed/orders_clean.csv", index=False)
order_items.to_csv("data/processed/order_items_clean.csv", index=False)

print("Data cleaning complete")