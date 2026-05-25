# Power BI Sales Forecasting Dashboard Specification

This document details the layout structure, reporting elements, and custom DAX calculations used to build the **Sales Forecasting & Planning Dashboard**.

## 1. Visual Layout & Color Palette

- **Aesthetic**: Futuristic High-Contrast Dashboard / Dark Slate
- **Primary Color**: `#00D2FF` (Neon Cyan for Forecasted/Projected metrics)
- **Secondary Color**: `#E0E0E0` (Soft White for Historical/Actual metrics)
- **Warning Color**: `#FF5252` (Soft Red for large under-forecast variances)
- **Background**: `#090D16` (Deep Midnight Blue)
- **Card Background**: `#111827` (Midnight Gray)

### Pages:
1. **Forecast Validation**: Compares historical actuals to machine learning forecasts, tracking model error.
2. **Future Demand Planning**: Operational inventory planning view displaying projected monthly/quarterly sales, required volume buffer, and target transactions.

---

## 2. DAX Measures

### A. Basic Forecast Measures
```dax
Actual Sales = 
CALCULATE(
    SUM(forecast_results[Sales]),
    forecast_results[Type] = "Actual"
)
```

```dax
Forecasted Sales = SUM(forecast_results[Forecasted_Sales])
```

```dax
Sales Variance = [Actual Sales] - [Forecasted_Sales]
```

### B. Forecast Performance Metrics
```dax
Forecast Bias % = 
DIVIDE(
    SUMX(forecast_results, [Sales] - [Forecasted_Sales]),
    SUM(forecast_results[Sales]),
    0
)
```

```dax
Mean Absolute Percentage Error (MAPE) = 
AVERAGEX(
    FILTER(forecast_results, forecast_results[Type] = "Forecast"),
    DIVIDE(
        ABS(forecast_results[Sales] - forecast_results[Forecasted_Sales]),
        forecast_results[Sales],
        0
    )
)
```

```dax
Forecast Accuracy = 1 - [MAPE]
```

### C. Inventory Planning Buffers
```dax
Projected Monthly Demand = 
SUMX(
    VALUES(forecast_results[Date].[Month]),
    [Forecasted Sales]
)
```

```dax
Safety Stock Buffer Qty = 
-- Recommends a 15% inventory safety margin for months with high forecast variance
[Forecasted Sales] * 0.15
```

---

## 3. Visualizations & Slicers

### Forecast Validation Page:
- **KPI Card Grid**:
  - Total 2024 Actual Sales (YTD)
  - Total 2024 Forecasted Sales (YTD)
  - Forecast Accuracy % (e.g. `89.5%`)
  - Mean Absolute Error ($)
- **Visuals**:
  - *Line Chart*: Actual Sales vs. Forecasted Sales (X-axis: Date, Legend: Metric Type).
  - *Bar Chart*: Forecast Variance by Quarter.
  - *Table*: Monthly view of Actuals, Forecasts, Variance ($), and Accuracy %.

### Future Demand Planning Page:
- **KPI Card Grid**:
  - Next Quarter Revenue Projection
  - Safety Stock Cost Estimate
  - Target Transaction Count
- **Visuals**:
  - *Area Chart*: Projected Sales with upper/lower bounds (represented by ± 1 RMSE standard error).
  - *Clustered Bar Chart*: Recommended Inventory stocking levels vs. forecasted sales by Month.
  - *Slicer Filters*: Year, Month, Target Accuracy Tier.
