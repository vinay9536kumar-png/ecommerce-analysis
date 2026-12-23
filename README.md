# E-commerce Sales Analysis

End-to-end data analysis of the Olist Brazilian E-commerce dataset: data cleaning with Python (pandas), business analysis with SQL (SQLite), and an interactive Power BI dashboard.

## Dataset

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle)

| Table | Rows |
|-------|------|
| orders | 99,441 |
| order items | 112,650 |
| products | 32,951 |
| customers | 99,441 |

All amounts are in Brazilian Real (R$). Revenue is the sum of item prices of delivered orders (freight excluded).

## Tools

- Python (pandas) for exploration and cleaning
- SQLite and SQL (joins, aggregations, subqueries) for analysis
- Power BI Desktop (DAX measures) for the dashboard

## Project Workflow

1. **Explore** (`explore.py`): checked shape, missing values and duplicates in every table.
2. **Clean** (`clean.py`):
   - Converted text columns to datetime
   - Added `delivery_days` and `is_late` columns
   - Fixed misspelled column names (`lenght` to `length`)
   - Filled 610 missing product categories with `unknown` and added English category names
3. **Load** (`load.py`): loaded the cleaned CSV files into a SQLite database.
4. **Analyze** (`analysis.py`): ran SQL queries for the business questions below.
5. **Visualize**: built the Power BI dashboard (`ecommerce-dashboard.pbix`).

## Key Insights

- **Delivery:** 96,478 of 99,441 orders (about 97%) were delivered. The overall late delivery rate is **6.77%**.
- **Revenue:** delivered orders generated **R$ 13.22M**.
- **Peak month:** November 2017 had 7,289 orders and R$ 987,765 revenue, about 52% more than October 2017 (likely a Black Friday effect).
- **Top categories:** health_beauty (R$ 1.23M), watches_gifts (R$ 1.17M) and bed_bath_table (R$ 1.02M).
- **Delivery problems by state:** Alagoas (AL) has the highest late rate at 21.41% (24 days average delivery), followed by Maranhao (MA) at 17.43% and Sergipe (SE) at 15.22%. Rio de Janeiro (RJ) has 12,350 orders with a 12.11% late rate, so it affects the most customers.
- **Retention:** only **3.0%** of customers (2,801 of 93,358) placed more than one order, so customer retention is the biggest opportunity.

## Recommendations

1. Improve logistics and carrier performance in AL, MA, SE and RJ.
2. Launch loyalty programs and follow-up offers to raise the repeat purchase rate.
3. Plan inventory and marketing ahead of the November peak.
4. Focus promotions on the top three categories.

## Dashboard

![Dashboard page 1](screenshots/dashboard_page1.png)
![Dashboard page 2](screenshots/dashboard_page2.png)

The dashboard has KPI cards (Revenue, Total Orders, Late Rate), a monthly revenue trend, top categories by revenue, and late delivery rate by state.

## Limitations

- Data for 2016 is very small, so it is not used for trend conclusions.
- Orders that are shipped, canceled or unavailable are excluded from revenue and late rate.
- Late delivery is measured only for delivered orders.

## Project Structure

```
ecommerce-analysis/
├── data/                      # raw Olist CSV files (not uploaded)
├── cleaned/                   # cleaned CSV files
├── results/                   # SQL query outputs
├── explore.py
├── clean.py
├── load.py
├── analysis.py
├── ecommerce-dashboard.pbix
└── README.md
```

## How to Run

```bash
pip install pandas
python explore.py
python clean.py
python load.py
python analysis.py
```

Download the dataset from Kaggle and place the CSV files in the `data` folder first.

## Author

Vinay Kumar | [GitHub](https://github.com/vinay9536kumar-png)
