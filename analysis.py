import os
import sqlite3

import pandas as pd

os.makedirs("results", exist_ok=True)
conn = sqlite3.connect("ecommerce.db")

queries = {
    "monthly_revenue": """
        SELECT substr(o.order_purchase_timestamp, 1, 7) AS month,
               COUNT(DISTINCT o.order_id) AS orders,
               ROUND(SUM(i.price), 2) AS revenue
        FROM orders o
        JOIN items i ON o.order_id = i.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY month
        ORDER BY month
    """,
    "top_categories": """
        SELECT p.category, ROUND(SUM(i.price), 2) AS revenue
        FROM items i
        JOIN orders o ON o.order_id = i.order_id
        JOIN products p ON p.product_id = i.product_id
        WHERE o.order_status = 'delivered'
        GROUP BY p.category
        ORDER BY revenue DESC
        LIMIT 10
    """,
    "state_delivery": """
        SELECT c.customer_state,
               COUNT(*) AS orders,
               ROUND(AVG(o.delivery_days), 1) AS avg_delivery_days,
               ROUND(AVG(o.is_late) * 100, 2) AS late_rate
        FROM orders o
        JOIN customers c ON c.customer_id = o.customer_id
        WHERE o.order_status = 'delivered'
        GROUP BY c.customer_state
        ORDER BY late_rate DESC
        LIMIT 10
    """,
    "repeat_customers": """
        SELECT COUNT(*) AS total_customers,
               SUM(order_count > 1) AS repeat_customers,
               ROUND(AVG(order_count > 1) * 100, 2) AS repeat_rate
        FROM (
            SELECT c.customer_unique_id, COUNT(*) AS order_count
            FROM orders o
            JOIN customers c ON c.customer_id = o.customer_id
            WHERE o.order_status = 'delivered'
            GROUP BY c.customer_unique_id
        )
    """,
}

for name, query in queries.items():
    df = pd.read_sql(query, conn)
    df.to_csv(f"results/{name}.csv", index=False)
    print(f"\n===== {name} =====")
    print(df.to_string(index=False))

conn.close()