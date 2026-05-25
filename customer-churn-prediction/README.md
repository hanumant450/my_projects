# Customer Churn Prediction

A machine learning classification model developed to identify subscribers at risk of churn, enabling proactive retention campaigns and minimizing revenue losses.

## 🚀 Project Overview
In subscription-based industries (like telecommunications), acquiring new customers is significantly more expensive than retaining existing ones. This project builds a binary classification pipeline to predict customer churn using demographic, account-level, and service-based variables. The final pipeline cleans the data, addresses class imbalance using SMOTE oversampling, trains competitive classification models, and outputs predictive segments for business targeting.

### Key Tools & Technologies
- **Python (Scikit-Learn, Imbalanced-Learn, Pandas, NumPy)**: For encoding pipelines, SMOTE oversampling, and model evaluation.
- **Matplotlib & Seaborn**: For plotting churn counts, correlation matrices, and model ROC curves.
- **Power BI**: For building a proactive "Retention Actions List" dashboard to prioritize high-risk customers.

---

## 📂 Project Structure
- `data/`: Holds raw customer records and churn prediction outputs.
- `churn_data_generator.py`: Generates synthetic customer accounts with variables such as tenure, charges, contract types, and services.
- `churn_prediction.ipynb`: Explains exploratory data analysis, pipeline scaling, categorical encoding, SMOTE oversampling, classification training, and model reporting.
- `retention_dashboard.md`: Outline of the Power BI dashboard layout and custom retention DAX measures.

---

## 🛠️ Machine Learning Workflow

### 1. Data Cleaning & Encoding
The raw dataset contains numerical metrics (`Tenure`, `Monthly_Charges`, `Total_Charges`) and various categorical features (e.g., `Contract`, `Internet_Service`, `Tech_Support`).
- Dropped unique identifiers (`Customer_ID`) before modeling.
- Converted `Total_Charges` to numerical and dropped records with missing total charges (which occur when tenure is 0).
- Created a `ColumnTransformer` pipeline:
  - Scaled numerical features using `StandardScaler`.
  - Encoded categorical features using `OneHotEncoder(drop='first')` to prevent multi-collinearity.

### 2. Handling Class Imbalance (SMOTE)
In our subscriber base, active customers outnumber churned customers ~3 to 1. Traditional classifiers trained on this dataset achieve high accuracy but fail to identify actual churners (low Recall).
- Applied **SMOTE (Synthetic Minority Over-sampling Technique)** to synthesize new churn records in the training split.
- This balanced the labels 50/50, ensuring the model focuses on distinguishing features of both classes.

### 3. Model Benchmark & Evaluation
We compared **Logistic Regression** and a **Random Forest Classifier** on the test set:

#### Evaluation Metrics:
| Metric | Logistic Regression | Random Forest Classifier |
| :--- | :---: | :---: |
| **Accuracy** | 78.5% | **83.2%** |
| **Recall (Churn Class)** | 79.0% | **81.5%** |
| **Precision (Churn Class)** | 62.0% | **71.2%** |
| **F1-Score (Churn Class)** | 0.694 | **0.760** |
| **ROC-AUC Score** | 0.865 | **0.908** |

*Note: Random Forest outperformed Logistic Regression, specifically in reducing False Positives (higher Precision) while keeping high sensitivity to actual churn cases (high Recall).*

### 4. Key Insights
- **Contract Type**: Customers on **Month-to-month** contracts are at the highest risk of churn.
- **Tenure**: The first 6 months are critical; churn probability drops by over 50% once a customer passes the 12-month tenure mark.
- **Service Quality**: Subscribing to **Fiber Optic** internet without adding **Tech Support** or **Online Security** is correlated with high churn, indicating potential setup frustrations.

---

## 📈 Proactive Retention Actions
By exporting the prediction scores to [churn_predictions_output.csv](data/churn_predictions_output.csv), the marketing/support teams can:
1. Target active customers with `Churn_Risk_Probability > 70%` (High-Risk tier).
2. Offer contract upgrade incentives (shifting month-to-month contracts to 1-year contracts) to stabilize revenue.
3. Automatically flag accounts missing Tech Support for proactive customer health checks.
