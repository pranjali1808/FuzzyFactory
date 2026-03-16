import pandas as pd

sessions = pd.read_csv("data/processed/sessions_clean.csv")
orders = pd.read_csv("data/processed/orders_clean.csv")

sales = orders.merge(
sessions,
on="website_session_id",
how="left"
)

sales.to_csv("data/processed/fuzzy_sales_dataset.csv", index=False)

print("Dataset integration complete")