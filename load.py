import sqlite3

import pandas as pd

conn = sqlite3.connect("ecommerce.db")

for name in ["orders", "items", "products", "customers"]:
    df = pd.read_csv(f"cleaned/{name}.csv")
    df.to_sql(name, conn, if_exists="replace", index=False)
    print(f"{name}: {len(df)} rows loaded")

query = """
SELECT order_status, COUNT(*) AS total_orders
FROM orders
GROUP BY order_status
ORDER BY total_orders DESC
"""
print(pd.read_sql(query, conn))

conn.close()