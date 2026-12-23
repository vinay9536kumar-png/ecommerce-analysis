import os
import pandas as pd

os.makedirs("cleaned", exist_ok=True)

orders = pd.read_csv("data/olist_orders_dataset.csv")
items = pd.read_csv("data/olist_order_items_dataset.csv")
products = pd.read_csv("data/olist_products_dataset.csv")
customers = pd.read_csv("data/olist_customers_dataset.csv")
translation = pd.read_csv("data/product_category_name_translation.csv")

# Convert text columns to datetime
date_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]
for col in date_cols:
    orders[col] = pd.to_datetime(orders[col])

items["shipping_limit_date"] = pd.to_datetime(items["shipping_limit_date"])

# Delivery metrics (empty for undelivered orders)
delivered = orders["order_delivered_customer_date"]
orders["delivery_days"] = (delivered - orders["order_purchase_timestamp"]).dt.days
late = delivered.dt.normalize() > orders["order_estimated_delivery_date"]
orders["is_late"] = late.astype("Int64").mask(delivered.isna())

# Fix spelling and add English category names
products = products.rename(columns={
    "product_name_lenght": "product_name_length",
    "product_description_lenght": "product_description_length",
})
products = products.merge(translation, on="product_category_name", how="left")
products["category"] = (
    products["product_category_name_english"]
    .fillna(products["product_category_name"])
    .fillna("unknown")
)

orders.to_csv("cleaned/orders.csv", index=False)
items.to_csv("cleaned/items.csv", index=False)
products.to_csv("cleaned/products.csv", index=False)
customers.to_csv("cleaned/customers.csv", index=False)

print(orders["order_status"].value_counts())
print("Late delivery rate:", round(orders["is_late"].mean() * 100, 2), "%")