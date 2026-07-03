import pandas as pd
import sqlite3
import os

def run_sql_aggregations():
    csv_file = "Telco-Customer-Churn.csv"
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found.")
        return

    # Load data into pandas DataFrame
    df = pd.read_csv(csv_file)
    print(f"Loaded dataset with {len(df)} rows.")

    # Create an in-memory SQLite database
    conn = sqlite3.connect(":memory:")
    
    # Write the data to a sqlite table
    df.to_sql("customers", conn, index=False, if_exists="replace")

    print("\n--- SQL Aggregation 1: Churn Rate by Contract Type ---")
    query1 = """
        SELECT 
            Contract, 
            COUNT(*) as Total_Customers,
            SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as Churned_Customers,
            ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) as Churn_Rate_Pct
        FROM customers
        GROUP BY Contract
        ORDER BY Churn_Rate_Pct DESC;
    """
    result1 = pd.read_sql_query(query1, conn)
    print(result1.to_string(index=False))

    print("\n--- SQL Aggregation 2: Average Monthly Charges by Internet Service and Churn ---")
    query2 = """
        SELECT 
            InternetService, 
            Churn, 
            COUNT(*) as Customer_Count,
            ROUND(AVG(MonthlyCharges), 2) as Avg_Monthly_Charges
        FROM customers
        GROUP BY InternetService, Churn
        ORDER BY InternetService, Churn;
    """
    result2 = pd.read_sql_query(query2, conn)
    print(result2.to_string(index=False))
    
    print("\n--- SQL Aggregation 3: Tenure Groups vs Churn ---")
    query3 = """
        SELECT 
            CASE 
                WHEN tenure <= 12 THEN '0-1 Year'
                WHEN tenure <= 24 THEN '1-2 Years'
                WHEN tenure <= 48 THEN '2-4 Years'
                ELSE '4+ Years'
            END as Tenure_Group,
            COUNT(*) as Total_Customers,
            SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) as Churned,
            ROUND(CAST(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) * 100, 2) as Churn_Rate_Pct
        FROM customers
        GROUP BY Tenure_Group
        ORDER BY Churn_Rate_Pct DESC;
    """
    result3 = pd.read_sql_query(query3, conn)
    print(result3.to_string(index=False))

    conn.close()

if __name__ == "__main__":
    run_sql_aggregations()
