# Power BI Customer Churn & Retention Dashboard Specification

This document details the layout structure, reporting elements, and custom DAX calculations used to build the **Customer Churn & Retention Dashboard**.

## 1. Visual Layout & Color Palette

- **Aesthetic**: Clean Corporate Dashboard / Light Slate
- **Primary Color**: `#E53935` (Crimson Red for High Risk/Churned segments)
- **Secondary Color**: `#1E88E5` (Blue for Active subscribers)
- **Background**: `#F8FAFC` (Light Gray-Blue)
- **Card Background**: `#FFFFFF` (White with light borders)

### Pages:
1. **Churn Health Overview**: Overall statistics, contract distributions, and churn segment summaries.
2. **Retention Actions List**: Detailed roster of customers categorized as "High Churn Risk" (probability > 70%) along with contact details, current charges, and active services to aid customer support teams.

---

## 2. DAX Measures

### A. Subscriber Health KPIs
```dax
Total Customers = DISTINCTCOUNT(churn_predictions_output[Customer_ID])
```

```dax
Churned Subscribers = 
CALCULATE(
    [Total Customers], 
    churn_predictions_output[Churn] = "Yes"
)
```

```dax
Historical Churn Rate = 
DIVIDE(
    [Churned Subscribers], 
    [Total Customers], 
    0
)
```

```dax
Active Subscribers = 
CALCULATE(
    [Total Customers], 
    churn_predictions_output[Churn] = "No"
)
```

### B. Machine Learning Risk Projections
```dax
High Risk Customers Count = 
CALCULATE(
    [Total Customers], 
    churn_predictions_output[Churn_Risk_Segment] = "High Risk",
    churn_predictions_output[Churn] = "No" -- Still active
)
```

```dax
Monthly Revenue at Risk = 
CALCULATE(
    SUM(churn_predictions_output[Monthly_Charges]),
    churn_predictions_output[Churn_Risk_Segment] = "High Risk",
    churn_predictions_output[Churn] = "No"
)
```

```dax
Average Churn Risk Probability = AVERAGE(churn_predictions_output[Churn_Risk_Probability])
```

---

## 3. Visualizations & Slicers

### Churn Health Overview Page:
- **KPI Card Grid**:
  - Total Active Subscribers
  - Historical Churn Rate %
  - High-Risk Active Customers (Proactive retention target)
  - Monthly Revenue at Risk ($)
- **Visuals**:
  - *Clustered Bar Chart*: Churn Rate by Contract Type (highlights Month-to-month contracts vs. 1/2 Year contracts).
  - *Donut Chart*: Active Customers by Churn Risk Segment (Low vs. Medium vs. High Risk).
  - *Line Chart*: Average Churn Risk Probability vs. Customer Tenure (demonstrates that churn risk drops significantly as customer tenure crosses 12 months).
  - *Slicers*: Contract Type, Internet Service (Fiber optic vs. DSL), Tech Support subscription (Yes/No).

### Retention Actions List Page:
- **KPI Card Grid**:
  - Actionable Customers Count
  - Total Potential Monthly Loss ($)
- **Interactive Matrix/Table**:
  - Roster containing: `Customer_ID`, `Tenure`, `Contract`, `Monthly_Charges`, `Churn_Risk_Probability` (sorted descending), and `Internet_Service`.
  - Conditional Formatting: Background color of `Churn_Risk_Probability` set to a gradient from light white (0.0) to soft red (1.0).
- **Slicers**: Churn Risk Segment, Payment Method, Senior Citizen.
