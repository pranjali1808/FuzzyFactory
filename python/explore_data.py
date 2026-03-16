import pandas as pd

sessions = pd.read_csv("data/raw/website_sessions.csv")
pageviews = pd.read_csv("data/raw/website_pageviews.csv")
orders = pd.read_csv("data/raw/orders.csv")
order_items = pd.read_csv("data/raw/order_items.csv")
refunds = pd.read_csv("data/raw/order_item_refunds.csv")
products = pd.read_csv("data/raw/products.csv")

print("Sessions:", sessions.shape)
print("Pageviews:", pageviews.shape)
print("Orders:", orders.shape)
print("Order Items:", order_items.shape)
print("Refunds:", refunds.shape)
print("Products:", products.shape)

print(sessions.head())
print(orders.head())
print(products.head())

print("Sessions columns:", sessions.columns)
print("Orders columns:", orders.columns)

print(sessions.isnull().sum())
print(orders.isnull().sum())

import matplotlib.pyplot as plt

sessions["created_at"] = pd.to_datetime(sessions["created_at"])

daily_sessions = sessions.groupby(
sessions["created_at"].dt.date
).size()

daily_sessions.plot()

plt.title("Daily Website Sessions")
plt.xlabel("Date")
plt.ylabel("Sessions")

plt.show()