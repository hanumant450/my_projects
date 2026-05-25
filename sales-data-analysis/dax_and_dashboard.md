# Power BI Dashboard Specification & DAX Measures

This document outlines the visual structure, layout guidelines, and custom DAX calculations used to build the **Sales Data Analysis Dashboard**.

## 1. Visual Layout & Color Palette

- **Aesthetic**: Modern Dark Mode / Premium Slate Gray
- **Primary Color**: `#1F4E79` (Navy Blue for Sales metrics)
- **Secondary Color**: `#2E7D32` (Forest Green for Profit metrics)
- **Background**: `#0F172A` (Slate Dark)
- **Card Background**: `#1E293B` (Dark Gray-Blue)
- **Font Family**: `Segoe UI` or `Outfit`

### Pages:
1. **Executive Overview**: High-level sales and profit numbers, monthly progress, regional overview.
2. **Product Deep Dive**: Category & subcategory comparisons, top/bottom performing items, discount sensitivity.
3. **Customer Analytics**: Customer ranking, LTV segments, regional/state drill-down filters.

---

## 2. DAX Measures

Create a dedicated table named `_Measures` and implement the following formulas:

### A. Core KPIs
```dax
Total Revenue = SUM(sales_data[Sales])
```

```dax
Total Profit = SUM(sales_data[Profit])
```

```dax
Total Quantity = SUM(sales_data[Quantity])
```

```dax
Profit Margin % = 
DIVIDE(
    [Total Profit], 
    [Total Revenue], 
    0
)
```

```dax
Total Orders = DISTINCTCOUNT(sales_data[Order_ID])
```

```dax
Average Order Value = 
DIVIDE(
    [Total Revenue], 
    [Total Orders], 
    0
)
```

### B. Time Intelligence
```dax
Revenue PY (Prior Year) = 
CALCULATE(
    [Total Revenue], 
    SAMEPERIODLASTYEAR('Calendar'[Date])
)
```

```dax
Revenue YoY Growth % = 
VAR PrevYear = [Revenue PY]
RETURN
DIVIDE(
    [Total Revenue] - PrevYear, 
    PrevYear, 
    0
)
```

```dax
Running Total Revenue = 
TOTALYTD(
    [Total Revenue], 
    'Calendar'[Date]
)
```

### C. Advanced Calculations
```dax
Average Discount % = AVERAGE(sales_data[Discount])
```

```dax
Customer LTV Segment = 
VAR CustSales = [Total Revenue]
RETURN
IF(CustSales >= 5000, "Platinum",
    IF(CustSales >= 2000, "Gold",
        IF(CustSales >= 500, "Silver", "Bronze")
    )
)
```

---

## 3. Dashboard Visuals & Components

### Executive Overview Page:
- **KPI Card Grid**:
  - Total Revenue (with YoY Growth% indicator)
  - Total Profit (with Profit Margin% indicator)
  - Total Orders
  - Average Order Value
- **Visuals**:
  - *Line and Clustered Column Chart*: Monthly Sales (Columns) & Profit Margin (Line) over time.
  - *Donut Chart*: Revenue by Category (Electronics vs. Furniture vs. Office Supplies).
  - *Map / Filled Map*: Revenue and Profit by State/Region.
  - *Slicers*: Year (`Order_Date`), Region, and Category.

### Product Deep Dive Page:
- **Visuals**:
  - *Bar Chart (Horizontal)*: Top 10 Products by Sales.
  - *Scatter Plot*: Sales vs. Profit Margin by Product Subcategory (used to identify products with high volume but low/negative margin).
  - *Matrix Visual*: Category → Subcategory → Product Name hierarchy showing Sales, Quantity, Average Discount, and Profit Margin.
