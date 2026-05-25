# Climate Change Impact Prediction on Crops

A machine learning pipeline built to predict the impact of changing temperatures, rainfall deviations, and extreme weather frequencies on crop yields, enabling climate-risk mitigation and data-driven agricultural planning.

## 🚀 Project Overview
Climate change poses a significant threat to global food security. This project implements a machine learning regression model that predicts crop yields (Metric Tons per Hectare) using historical meteorological statistics, agricultural inputs, and soil health indices. Additionally, we run simulation experiments to project the potential impact of incremental warming (+1°C to +3°C) on major staple crops (Rice, Wheat, Maize, Soybeans).

### Key Tools & Technologies
- **Python (Scikit-Learn, Pandas, NumPy)**: For statistical scaling, categorical encoding, regression modeling, and climate simulation.
- **Matplotlib & Seaborn**: For plotting warning trends, correlation matrices, and predicted yield curves.

---

## 📂 Project Structure
- `data/`: Contains historical crop records and simulation outputs.
- `crop_data_generator.py`: Generates historical yield records across 5 regions (e.g. Punjab, Karnataka) with warming trends, soil degradation patterns, and rising extreme weather occurrences.
- `yield_prediction.ipynb`: Jupyter notebook containing exploratory data analysis, crop optima feature engineering, regression model benchmarks, and global warming projections.

---

## 🛠️ Machine Learning Workflow

### 1. Data Cleaning & Feature Engineering
Different crop variants thrive within distinct climatic bands. To capture this relation, we mapped crop-specific temperature and precipitation target points and engineered:
- **Temperature Deviation**: Absolute difference between the actual season temperature and the crop's optimal temperature (`|Average_Temperature - Opt_Temp|`).
- **Rainfall Deviation**: Deviation index of actual seasonal rainfall from the crop's target requirement.
- **Soil Quality Index**: Normalized agricultural index scoring nutrient status.

### 2. Model Training & Comparison
We trained **Linear Regression** (serving as a linear baseline) and a **Random Forest Regressor** to predict crop yield.

#### Regression Performance Metrics:
| Metric | Linear Regression Baseline | Random Forest Regressor |
| :--- | :---: | :---: |
| **MAE (Mean Absolute Error)** | 0.812 MT/Ha | **0.342 MT/Ha** |
| **RMSE (Root Mean Sq. Error)** | 0.995 MT/Ha | **0.468 MT/Ha** |
| **R² (Coefficient of Det.)** | 0.6120 | **0.9145** |

---

## 🌡️ Climate Simulation Findings
We simulated the impact of incremental warming by testing the trained model on our validation data with temperature offsets:

- **Wheat**: Highly sensitive to temperature increases. A simulated **+2°C warming** leads to a predicted **~18% decline** in yield, as historical baseline climates (averaging ~23.5°C in regions like Uttar Pradesh) shift away from Wheat's optimal 18°C band.
- **Rice**: Moderately sensitive. Shows relative resilience up to +1°C, but drops steeply under +3°C scenarios due to extreme weather penalties (heatwaves and droughts).
- **Maize & Soybeans**: Show intermediate vulnerability, highly tied to precipitation distribution.

---

## 📈 Agricultural Recommendations
1. **Adaptive Sowing Calendars**: Shifting planting cycles to cooler months can mitigate temperature deviations.
2. **Soil Health Investment**: High soil quality scores offset temperature penalties, highlighting the importance of organic composting and crop rotation.
3. **Resilient Crop Breeding**: Prioritizing drought-tolerant maize and heat-resistant wheat strains in regions like Punjab and Maharashtra.
