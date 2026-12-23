import pandas as pd

files = {
    "orders": "data/olist_orders_dataset.csv",
    "items": "data/olist_order_items_dataset.csv",
    "products": "data/olist_products_dataset.csv",
    "customers": "data/olist_customers_dataset.csv",
}

for name, path in files.items():
    df = pd.read_csv(path)
    print(f"\n===== {name} =====")
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print("Missing values:\n", df.isnull().sum())
    print("Duplicate rows:", df.duplicated().sum())