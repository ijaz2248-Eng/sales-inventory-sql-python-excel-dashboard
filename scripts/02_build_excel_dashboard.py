"""Build Excel dashboard from KPI CSVs.

Run:
    python scripts/02_build_excel_dashboard.py
"""
import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.utils.dataframe import dataframe_to_rows
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.chart import LineChart, BarChart, Reference
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.formatting.rule import ColorScaleRule

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
KPI_DIR = os.path.join(BASE_DIR, "data", "kpis")
OUT_PATH = os.path.join(BASE_DIR, "dashboard", "Engnr_Ijaz_Ahmad_Data_Analyst_Dashboard.xlsx")
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)

monthly = pd.read_csv(os.path.join(KPI_DIR, "kpi_monthly.csv"))
top_products = pd.read_csv(os.path.join(KPI_DIR, "kpi_top_products.csv"))
cat_share = pd.read_csv(os.path.join(KPI_DIR, "kpi_monthly_category_share.csv"))
daily = pd.read_csv(os.path.join(KPI_DIR, "kpi_daily.csv"))

wb = Workbook()
wb.active.title = "Overview"

thin = Side(style="thin", color="D1D5DB")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def add_table(ws, df, start_row, start_col, table_name):
    for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), start=start_row):
        for c_idx, val in enumerate(row, start=start_col):
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.border = border
            if r_idx == start_row:
                cell.font = Font(bold=True)
                cell.fill = PatternFill("solid", fgColor="F3F4F6")
                cell.alignment = Alignment(horizontal="center")
    end_row = start_row + len(df)
    end_col = start_col + df.shape[1] - 1
    tab = Table(displayName=table_name, ref=f"{ws.cell(start_row, start_col).coordinate}:{ws.cell(end_row, end_col).coordinate}")
    tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tab)
    return (start_row, start_col, end_row, end_col)

ws_over = wb["Overview"]
ws_month = wb.create_sheet("Monthly")
ws_prod = wb.create_sheet("Top Products")
ws_heat = wb.create_sheet("Heatmap Grid")
ws_data = wb.create_sheet("Data")

ws_over["A1"] = "Engnr Ijaz Ahmad – Data Analyst"
ws_over["A1"].font = Font(size=18, bold=True)

add_table(ws_month, monthly, 1, 1, "tblMonthly")
add_table(ws_prod, top_products.head(30), 1, 1, "tblTopProducts")
add_table(ws_data, cat_share, 1, 1, "tblCatShare")

# Line chart
line = LineChart()
line.title = "Monthly Trend: Net Sales & Gross Profit"
data_ref = Reference(ws_month, min_col=6, max_col=8, min_row=1, max_row=1+len(monthly))  # net_sales..gross_profit depends on column order
cats_ref = Reference(ws_month, min_col=1, min_row=2, max_row=1+len(monthly))
line.add_data(data_ref, titles_from_data=True)
line.set_categories(cats_ref)
line.height = 10
line.width = 22
ws_month.add_chart(line, "A16")

# Heatmap grid (Month columns)
daily["date"] = pd.to_datetime(daily["date"])
daily["month"] = daily["date"].dt.to_period("M").astype(str)
daily["day"] = daily["date"].dt.day
grid = pd.DataFrame({"day": range(1, 32)})
for per in sorted(daily["month"].unique()):
    col = pd.to_datetime(per + "-01").strftime("%b")
    mapp = dict(zip(daily.loc[daily["month"]==per, "day"], daily.loc[daily["month"]==per, "net_sales"]))
    grid[col] = grid["day"].map(lambda x: float(mapp.get(x, float("nan"))))

add_table(ws_heat, grid, 3, 1, "tblHeatmap")
min_row, max_row = 4, 3+len(grid)
min_col, max_col = 2, 1+grid.shape[1]
rng_ref = f"{ws_heat.cell(min_row, min_col).coordinate}:{ws_heat.cell(max_row, max_col).coordinate}"
ws_heat.conditional_formatting.add(
    rng_ref,
    ColorScaleRule(start_type='min', start_color='FFFFFF',
                   mid_type='percentile', mid_value=50, mid_color='FDE68A',
                   end_type='max', end_color='F97316')
)

wb.save(OUT_PATH)
print("✅ Dashboard built:", OUT_PATH)
