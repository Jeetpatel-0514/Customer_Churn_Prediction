# Customer Churn Prediction 📉

This project demonstrates an end-to-end machine learning pipeline to predict customer churn using the Telco Customer Churn dataset.

## 🎯 Key Achievements
* **Built a churn prediction model achieving ~80.6% accuracy, identifying key drivers of customer attrition.**
* Handled missing data, performed categorical encoding, and scaled numerical features.
* Demonstrated SQL aggregation skills using in-memory SQLite to analyze churn by contract types, internet services, and tenure groups.
* Compared Logistic Regression and Random Forest classifiers.

## 🗂️ Project Structure
* `download_data.py`: Script to automatically fetch the Telco Customer Churn dataset.
* `sql_aggregation.py`: Loads the dataset into a SQLite database and performs SQL aggregations (e.g., churn rate by contract type).
* `churn_prediction.py`: The core ML pipeline (EDA, preprocessing, training, and evaluation).

## 🚀 How to Run

1. **Install Dependencies:**
   ```bash
   pip install pandas scikit-learn
   ```

2. **Download the Data:**
   ```bash
   python download_data.py
   ```

3. **Run SQL Aggregations (Optional):**
   ```bash
   python sql_aggregation.py
   ```

4. **Train and Evaluate the ML Models:**
   ```bash
   python churn_prediction.py
   ```

## 📊 Model Performance

| Metric | Logistic Regression | Random Forest |
| :--- | :--- | :--- |
| **Accuracy** | 80.62% | 78.64% |
| **Precision** | 65.93% | 62.21% |
| **Recall** | 55.88% | 49.73% |
| **ROC-AUC** | 84.22% | 82.49% |

## 🔑 Key Drivers of Churn
Based on Random Forest feature importances, the top factors influencing customer attrition are:
1. **TotalCharges** 
2. **Tenure** 
3. **MonthlyCharges** 
4. **Electronic Check (Payment Method)** 
5. **Fiber Optic (Internet Service)** 
