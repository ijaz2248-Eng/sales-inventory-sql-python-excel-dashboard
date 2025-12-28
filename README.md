# Sales & Inventory Analytics System (SQL + Python + Excel)

**Business:** Pharmacy  
**Currency:** USD  
**Period:** 2025-01-01 → 2025-12-31  
**Dashboard:** *Engnr Ijaz Ahmad – Data Analyst*  

## Outputs
- `data/sqlite/sales_inventory.db` — SQLite database
- `data/kpis/*.csv` — KPI exports used for reporting
- `dashboard/Engnr_Ijaz_Ahmad_Data_Analyst_Dashboard.xlsx` — Excel dashboard (light theme)

## KPIs included
- Monthly: Net Sales, COGS, Gross Profit, Gross Margin %, Orders, Units, AOV
- Inventory: Ending inventory value, inventory turnover, days of inventory (approx), stockout rate
- Branch performance (monthly + total)
- Product performance (top products)
- Category share by month
- Daily KPI table + heatmap grid
## 📊 Project Visuals

Key dashboards and analytics outputs are available in the
[`screenshots/`](screenshots) folder, including:

- Executive KPI dashboard
- Sales & profit trends
- Category and product performance
- Inventory and profit analysis
- Database schema

## Repository structure
```
.
├─ data/
│  ├─ sqlite/
│  │  └─ sales_inventory.db
│  └─ kpis/
│     ├─ kpi_monthly.csv
│     ├─ kpi_top_products.csv
│     ├─ kpi_branch_summary.csv
│     ├─ kpi_branch_monthly.csv
│     ├─ kpi_monthly_category_share.csv
│     ├─ kpi_daily.csv
│     ├─ kpi_reorder_alerts_last_month.csv
│     └─ kpi_stockouts_last_month.csv
├─ dashboard/
│  └─ Engnr_Ijaz_Ahmad_Data_Analyst_Dashboard.xlsx
├─ scripts/
│  ├─ 01_extract_kpis.py
│  └─ 02_build_excel_dashboard.py
├─ requirements.txt
└─ README.md
```

## How to run (Windows 11)
1. Create a virtual environment:
   - `python -m venv .venv`
   - `.venv\Scripts\activate`

2. Install dependencies:
   - `pip install -r requirements.txt`

3. (Optional) Recompute KPI CSVs:
   - `python scripts\01_extract_kpis.py`

4. (Optional) Rebuild the Excel dashboard:
   - `python scripts\02_build_excel_dashboard.py`

## Notes (Portfolio-ready)
- Data is simulated (no real company data).
- Inventory calculations are **approximate** and designed for analytics/reporting practice.
