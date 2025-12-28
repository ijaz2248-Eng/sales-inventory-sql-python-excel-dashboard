"""Extract KPI CSVs from SQLite.

Run:
    python scripts/01_extract_kpis.py
"""
import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "data", "sqlite", "sales_inventory.db")
OUT_DIR = os.path.join(BASE_DIR, "data", "kpis")
os.makedirs(OUT_DIR, exist_ok=True)

def q(sql: str) -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as con:
        return pd.read_sql_query(sql, con)

# Monthly KPI (sales)
monthly = q("""
WITH s AS (
  SELECT
    strftime('%Y-%m', invoice_datetime) AS month,
    COUNT(DISTINCT invoice_id) AS invoices,
    SUM(sl.quantity) AS units,
    SUM(sl.quantity * sl.unit_price) AS gross_sales,
    SUM(sl.discount_amount) AS discounts,
    SUM(sl.net_sales) AS net_sales,
    SUM(sl.cogs) AS cogs,
    SUM(sl.net_sales - sl.cogs) AS gross_profit,
    SUM(sl.tax_amount) AS tax
  FROM sales_invoices si
  JOIN sales_lines sl USING(invoice_id)
  GROUP BY 1
)
SELECT
  month,
  invoices,
  units,
  ROUND(gross_sales, 2) AS gross_sales,
  ROUND(discounts, 2) AS discounts,
  ROUND(net_sales, 2) AS net_sales,
  ROUND(cogs, 2) AS cogs,
  ROUND(gross_profit, 2) AS gross_profit,
  ROUND(CASE WHEN net_sales > 0 THEN gross_profit / net_sales * 100 ELSE 0 END, 2) AS gross_margin_pct,
  ROUND(CASE WHEN invoices > 0 THEN net_sales / invoices ELSE 0 END, 2) AS avg_order_value,
  ROUND(tax, 2) AS tax
FROM s
ORDER BY month;
""")

monthly.to_csv(os.path.join(OUT_DIR, "kpi_monthly.csv"), index=False)

# Top products KPI
top_products = q("""
SELECT
  p.sku,
  p.product_name,
  c.category_name,
  p.brand,
  COUNT(DISTINCT sl.invoice_id) AS invoices,
  SUM(sl.quantity) AS units,
  ROUND(SUM(sl.net_sales), 2) AS net_sales,
  ROUND(SUM(sl.cogs), 2) AS cogs,
  ROUND(SUM(sl.net_sales - sl.cogs), 2) AS gross_profit,
  ROUND(CASE WHEN SUM(sl.net_sales) > 0 THEN SUM(sl.net_sales - sl.cogs) / SUM(sl.net_sales) * 100 ELSE 0 END, 2) AS gross_margin_pct
FROM sales_lines sl
JOIN products p USING(product_id)
JOIN categories c USING(category_id)
GROUP BY 1,2,3,4
ORDER BY net_sales DESC
LIMIT 200;
""")

top_products.to_csv(os.path.join(OUT_DIR, "kpi_top_products.csv"), index=False)

print("✅ KPI CSVs exported to:", OUT_DIR)
