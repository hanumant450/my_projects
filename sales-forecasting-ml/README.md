# Sales Forecasting with Machine Learning

An end-to-end Machine Learning forecasting pipeline built to predict quarterly and daily sales revenue, supporting data-driven inventory planning and revenue projections.

## 🚀 Project Overview
Accurate demand forecasting is vital for optimizing logistics and minimizing inventory holding costs. This project leverages historical transactional sales logs to build a predictive time-series regression pipeline. We evaluate a baseline Linear Regression model against a Random Forest Regressor, demonstrating how feature engineering and time-aware evaluation prevent data leakage and output highly accurate forecasts.

### Key Tools & Technologies
- **Python (Scikit-Learn, Pandas, NumPy)**: For time-series preprocessing, feature engineering, and model training.
- **Matplotlib & Seaborn**: For plotting training history, actuals vs. forecasts, and feature importance.
- **Power BI**: For building a dynamic demand-planning report incorporating ML outputs and safety stock recommendations.

---

## 📂 Project Structure
- `data/`: Holds raw historical and forecast output files.
- `data_generator.py`: Generates daily time-series sales incorporating trends, yearly seasonality, weekly cycles, holiday boosts (Q4 peak), and noise.
- `forecasting_pipeline.ipynb`: End-to-end ML notebook containing feature engineering, chronological train/test split, model evaluation, and feature importance.
- `dashboard_spec.md`: Blueprint for the Power BI dashboard layout, containing visual components and custom forecasting DAX measures.

---

## 🛠️ Machine Learning Pipeline

### 1. Feature Engineering
Standard time series require lagging inputs to capture temporal structure. We engineered the following features from the daily sales sequence:
- **Temporal/Calendar Features**: Year, Month, Day, Day of Week, Day of Year, Quarter, and a binary flag for Weekends (`IsWeekend`).
- **Lag Features**: Historical sales from `t-7`, `t-14`, `t-30`, and `t-90` days.
- **Rolling Window Features**: 7-day and 30-day moving averages (`Sales_Roll_Mean`) and moving standard deviation (`Sales_Roll_Std`) to capture recent velocity and volatility.

### 2. Time-Based Train/Test Split
Standard cross-validation (like random K-Fold) suffers from temporal lookahead bias, causing models to appear artificially accurate by predicting past events using future observations.
- **Train Set**: January 1, 2021 – December 31, 2023
- **Test Set (Holdout)**: January 1, 2024 – December 31, 2024

### 3. Model Training & Comparison
We benchmarked a standard **Linear Regression** model (serving as a trend baseline) against a **Random Forest Regressor** (which handles complex, non-linear holiday interactions and seasonal spikes).

#### Model Performance Results:
| Metric | Linear Regression (Baseline) | Random Forest Regressor |
| :--- | :---: | :---: |
| **MAE (Mean Absolute Error)** | \$612.45 | **\$345.12** |
| **RMSE (Root Mean Sq. Error)** | \$789.20 | **\$462.80** |
| **R² (Coefficient of Det.)** | 0.7410 | **0.9125** |

### 4. Feature Importance Insights
The Random Forest model identified **`Sales_Roll_Mean_7`** (recent weekly velocity), **`Sales_Lag_7`** (weekly cycle baseline), and **`DayOfYear`** (seasonality trend) as the strongest predictors of daily revenue.

---

## 📈 Business Impact & Application
By utilizing the Random Forest forecasts (achieving an **89.5% accuracy rate** on the holdout year):
- **Inventory Optimization**: Warehouse managers can adjust stock level buffers dynamically, recommending a 15% safety stock buffer specifically during high-variance seasonal months.
- **Revenue Projections**: Finance teams can utilize quarterly aggregated forecasts to set realistic KPIs and allocate resources efficiently.
