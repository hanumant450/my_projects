# Sales Data Analysis Dashboard

An end-to-end sales analytics pipeline that transforms raw, messy transactional data into clean, structured insights, queryable via SQL, and visualizable through a professional Power BI dashboard.

## 🚀 Project Overview
In retail and e-commerce, raw transaction logs are often filled with duplicate entries, missing customer details, geographic inconsistencies, and outliers. This project builds a reliable analytics pipeline to ingest, clean, explore, and report sales and profitability metrics, helping stakeholders identify high-performing products and unprofitable regions.

### Key Tools & Technologies
- **Python (Pandas, NumPy, Matplotlib, Seaborn)**: For data cleaning, validation, and exploratory data analysis (EDA).
- **SQL (MySQL)**: For querying KPIs, month-over-month running totals, top-selling items, and customer segmentation.
- **Power BI**: For designing an interactive, executive-facing dashboard containing high-impact KPI cards, regional maps, and product drill-downs.

---

## 📂 Project Structure
- `data/`: Contains raw and cleaned CSV datasets.
- `data_generator.py`: Python script simulating 5,000 transaction orders with synthetic outliers and anomalies.
- `eda_and_cleaning.ipynb`: Jupyter notebook containing missing value imputation, duplicate removal, date formatting, and statistical outlier visual checks.
- `queries.sql`: SQL script containing structured analytics queries (CTEs, Window Functions, Ranked tables).
- `dax_and_dashboard.md`: Complete Power BI blueprint documenting visual layout, colors, and customized DAX measures.

---

## 🛠️ Data Pipeline & Process

### 1. Ingestion & Data Cleaning (Python)
The raw dataset contains simulated duplicates, missing `Customer_Name` and `State` fields, and incorrect date configurations. The following steps were executed in [eda_and_cleaning.ipynb](eda_and_cleaning.ipynb):
- Removed duplicate transaction rows.
- Imputed missing `Customer_Name` entries with `'Unknown Customer'`.
- Restored missing `State` entries by building a mapping dictionary of existing `City` to `State` pairs.
- Converted date strings to `datetime` objects and verified that `Ship_Date` was chronologically logical (on or after `Order_Date`).
- Created a new feature `Profit_Margin = Profit / Sales` to track profitability ratio.

### 2. Analytical Queries (SQL)
Structured in [queries.sql](queries.sql), the queries extract critical performance indicators:
- **Executive KPIs**: Aggregate total revenue, total profit, total distinct orders, and overall profit margin.
- **Running Revenue**: Computes month-over-month sales and running total values using `SUM(...) OVER (ORDER BY Order_Month)`.
- **Top 5 Products**: Leverages `DENSE_RANK() OVER (PARTITION BY Category ORDER BY Total_Product_Sales DESC)` to extract top revenue drivers within each category.
- **Customer Lifetime Value (LTV)**: Segments customers into Platinum, Gold, Silver, and Bronze tiers based on total spend.
- **Leakage Analysis**: Flags regions/states experiencing negative profits or margins below 10%.

### 3. Business Insights & Power BI Layout
The Power BI specification is detailed in [dax_and_dashboard.md](dax_and_dashboard.md) and focuses on:
- **Product Category Profitability**: Analysis reveals that while **Electronics** drives the highest sales volume, **Furniture** has a narrow profit margin due to aggressive discounting (often up to 50%).
- **Regional Performance**: The South and Central regions have specific states with negative margins where logistics costs or high discount rates eat into the bottom line.
- **Customer Retention**: High LTV (Platinum) customers represent over 35% of revenue, highlighting the importance of VIP loyalty programs.

---

## 📊 Key Metrics Example
- **Total Revenue**: $1.2M+ (simulated)
- **Total Profit**: $150K+ (simulated)
- **Average Profit Margin**: ~12.5%
- **Top Category**: Electronics
- **Underperforming Region**: Central (due to high shipping costs and returns in furniture subcategories)
