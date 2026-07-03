import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, roc_auc_score, classification_report

def run_churn_prediction():
    csv_file = "Telco-Customer-Churn.csv"
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found.")
        return

    # 1. Load Data
    print("Loading data...")
    df = pd.read_csv(csv_file)
    
    # 2. EDA & Preprocessing
    print("Preprocessing data...")
    # Drop customer ID as it's not useful for prediction
    df.drop('customerID', axis=1, inplace=True)
    
    # Handle TotalCharges: it has some blank strings " " for new customers
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
    
    # Fill missing TotalCharges with 0 (since they have 0 tenure usually)
    df['TotalCharges'] = df['TotalCharges'].fillna(0)
    
    # Separate features and target
    X = df.drop('Churn', axis=1)
    y = df['Churn']
    
    # Encode target
    le = LabelEncoder()
    y = le.fit_transform(y) # Yes = 1, No = 0
    
    # One-Hot Encode categorical variables
    categorical_cols = X.select_dtypes(include=['object', 'str']).columns
    X = pd.get_dummies(X, columns=categorical_cols, drop_first=True)
    
    # Scale numerical features
    num_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']
    scaler = StandardScaler()
    X[num_cols] = scaler.fit_transform(X[num_cols])
    
    # 3. Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # 4. Model Training
    print("Training Logistic Regression...")
    lr_model = LogisticRegression(max_iter=1000, random_state=42)
    lr_model.fit(X_train, y_train)
    
    print("Training Random Forest...")
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    
    # 5. Evaluation
    def evaluate_model(name, model, X_test, y_test):
        y_pred = model.predict(X_test)
        y_prob = model.predict_proba(X_test)[:, 1]
        
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_prob)
        
        print(f"\n--- {name} Performance ---")
        print(f"Accuracy:  {acc:.4f}")
        print(f"Precision: {prec:.4f}")
        print(f"Recall:    {rec:.4f}")
        print(f"ROC-AUC:   {roc_auc:.4f}")
        return {"Accuracy": acc, "Precision": prec, "Recall": rec, "ROC-AUC": roc_auc}

    evaluate_model("Logistic Regression", lr_model, X_test, y_test)
    evaluate_model("Random Forest", rf_model, X_test, y_test)
    
    # 6. Feature Importance (from Random Forest)
    print("\n--- Key Drivers of Churn (Random Forest Feature Importances) ---")
    importances = rf_model.feature_importances_
    feature_names = X.columns
    feature_imp_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances})
    feature_imp_df = feature_imp_df.sort_values(by='Importance', ascending=False)
    
    print(feature_imp_df.head(10).to_string(index=False))

if __name__ == "__main__":
    run_churn_prediction()
