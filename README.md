# Data Science & Machine Learning Project Portfolio

Welcome to the **Data Science, Machine Learning, and Business Intelligence Portfolio**. This repository is a curated suite of four end-to-end data products designed to solve real-world business and environmental challenges. Each project spans synthetic data simulation, exploratory data analysis (EDA), predictive modeling, and strategic reporting blueprints.

---

## 🛠️ Unified Portfolio Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit_learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=power-bi&logoColor=black)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)

| Project | Domain | Key Technologies | Core Focus |
| :--- | :--- | :--- | :--- |
| [**Sales Data Analysis**](./sales-data-analysis/) | Business Intelligence | Python, Pandas, MySQL, Power BI, DAX | ETL, Cleaning, SQL KPI Queries, Exec Dashboard |
| [**Sales Forecasting**](./sales-forecasting-ml/) | Time-Series Forecasting | Python, Scikit-Learn, Random Forest, Power BI | Chronological Train/Test, Feature Lags, Rolling Averages |
| [**Customer Churn**](./customer-churn-prediction/) | Customer Retention | Python, Imbalanced-Learn, SMOTE, Classification | Addressing Class Imbalance, Risk Segmentation |
| [**Climate Crop Yield**](./climate-change-crop-yield/) | Agritech / Climate Risk | Python, Scikit-Learn, Regression, Simulation | Climate Optimum Deviations, Warming Stress Tests |

---

## 🏗️ Portfolio-Wide Data & Pipeline Flow

The following architecture illustrates how raw data is simulated, processed, modeled, and delivered as high-value insights across all projects:

```mermaid
graph TD
    A[Synthetic Data Generators<br>Python / NumPy] -->|Raw CSVs / Outliers| B(Data Cleaning & Preprocessing<br>Pandas / Jupyter Notebooks)
    
    B -->|Cleaned Features| C1[Exploratory Data Analysis<br>Matplotlib / Seaborn]
    B -->|Relational Schemas| C2[Analytical Databases<br>SQL Queries & CTEs]
    B -->|Time-Series / Features| C3[Predictive Modeling<br>Scikit-Learn ML Pipelines]
    
    C2 -->|KPIs / DAX Measures| D1[Power BI Dashboards<br>Executive Reports]
    C3 -->|Model Evaluation & Scores| D2[Prediction Dashboards<br>Actionable Lists]
    
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#bbf,stroke:#333,stroke-width:2px
    style C3 fill:#dfd,stroke:#333,stroke-width:2px
    style D1 fill:#fdb,stroke:#333,stroke-width:2px
    style D2 fill:#fdb,stroke:#333,stroke-width:2px
```

---

## 📂 Project Showcase

### 1. [Sales Data Analysis Dashboard](./sales-data-analysis/)
Transforming raw transactional records with anomalies, missing information, and duplicates into clear, queryable database tables and executive-facing dashboards.
*   **ETL Pipeline**: Cleans transaction sequences, imputes missing names, and dynamically resolves geographic city-to-state mappings using Pandas in [`eda_and_cleaning.ipynb`](./sales-data-analysis/eda_and_cleaning.ipynb).
*   **Database Analytics**: Leverages advanced Common Table Expressions (CTEs), window functions, and `DENSE_RANK()` in [`queries.sql`](./sales-data-analysis/queries.sql) to report running revenue, top-selling product categories, and VIP customer segments.
*   **Business Intelligence**: Features a detailed blueprint in [`dax_and_dashboard.md`](./sales-data-analysis/dax_and_dashboard.md) for custom Power BI designs, mapping logistics leakage and margin analysis.

### 2. [Sales Forecasting with Machine Learning](./sales-forecasting-ml/)
Deploying a time-aware predictive regression pipeline to forecast daily and quarterly retail demand, helping streamline inventory levels.
*   **Feature Engineering**: Creates chronological lag features (`t-7`, `t-30`, `t-90`), rolling mean, and rolling standard deviation parameters to capture temporal patterns.
*   **Time-Aware Split**: Avoids lookahead bias by splitting training and validation data chronologically (e.g. 2021-2023 for training, 2024 as holdout validation).
*   **Benchmarking**: Outperforms a standard Linear Regression baseline by training a Random Forest Regressor in [`forecasting_pipeline.ipynb`](./sales-forecasting-ml/forecasting_pipeline.ipynb), reducing Root Mean Square Error (RMSE) by **~41%** (achieving an R² score of **0.9125**).

### 3. [Customer Churn Prediction](./customer-churn-prediction/)
Building a robust classification system to identify subscribers at risk of canceling services, allowing marketing teams to initiate proactive retention campaigns.
*   **Imbalance Resolution**: Uses **SMOTE (Synthetic Minority Over-sampling Technique)** in [`churn_prediction.ipynb`](./customer-churn-prediction/churn_prediction.ipynb) to handle highly skewed 3:1 class distributions.
*   **Feature Importance**: Identifies month-to-month contracts, short subscription tenures (first 6 months), and high monthly charges without Tech Support as the primary drivers of subscriber loss.
*   **Model Performance**: Achieves a high ROC-AUC score of **0.908** using a Random Forest Classifier, maintaining a **81.5% Recall** rate on high-risk accounts.

### 4. [Climate Change Impact Prediction on Crops](./climate-change-crop-yield/)
Quantifying the impact of global warming, rainfall anomalies, and extreme weather occurrences on major staple crops (Wheat, Rice, Maize, Soybeans).
*   **Optima Deviations**: Engineers crop-specific features representing temperature and precipitation deviations from biological growth optimums.
*   **Incremental Warming Simulation**: Conducts stress-test simulations in [`yield_prediction.ipynb`](./climate-change-crop-yield/yield_prediction.ipynb) by offsetting temperature inputs from +1°C to +3°C.
*   **Key Findings**: Projects an **~18% decline** in wheat crop yield under a +2°C warming scenario due to historical geographic bands shifting away from the ideal 18°C temperature window.

---

## 🚀 Quick Start & Execution Guide

Follow these steps to run the data simulators and explore the pipelines locally:

### 1. Clone & Set Up Environment
Ensure you have Python 3.10+ installed. Open your terminal in the `my_projects` directory and execute:
```bash
# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On Linux / macOS:
source venv/bin/activate

# Install essential dependencies
pip install pandas numpy scikit-learn imbalanced-learn matplotlib seaborn ipykernel
```

### 2. Generate Synthetic Datasets
Each project folder contains a standalone data generator to seed the project. You can run them sequentially:
```bash
# Sales Data Analysis Data
python sales-data-analysis/data_generator.py

# Sales Forecasting Data
python sales-forecasting-ml/data_generator.py

# Customer Churn Data
python customer-churn-prediction/churn_data_generator.py

# Climate Crop Yield Data
python climate-change-crop-yield/crop_data_generator.py
```
*Running the generators will populate `data/` directories within each respective project folder with realistic raw CSV files containing intentional outliers, trends, and anomalies.*

### 3. Explore the Notebooks
To run the exploratory and predictive Jupyter Notebooks, launch the Jupyter interface:
```bash
jupyter notebook
# Or open the directory directly in VS Code and select the virtual environment (.venv) as the active kernel.
```
Navigate to any of the `.ipynb` files to execute the data pipelines step-by-step!