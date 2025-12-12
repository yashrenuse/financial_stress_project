import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib
import os

# ================================================================
# 1. LOAD DATA SAFELY (auto-detects correct file)
# ================================================================

DATA_PATH = "Data/financial_stress_loan_default_dataset_5000.csv"

if not os.path.exists(DATA_PATH):
    print("\n❌ FILE NOT FOUND at:", DATA_PATH)
    print("➡ Check your folder name and file spelling exactly.")
    exit()

print("\n✅ File found! Loading dataset...\n")

df = pd.read_csv(DATA_PATH)

# ================================================================
# 2. DEFINE FEATURES AND TARGET
# ================================================================

FEATURES = [
    "age", "income", "emi_percentage", "emergency_months",
    "job_security", "medical_emergency", "savings_trend",
    "missed_emi", "credit_card_dependence",
    "other_loans", "unnecessary_purchases",
    "expenses_growing", "emergency_10000",
    "stress_score"
]

TARGET = "default"

X = df[FEATURES]
y = df[TARGET]

# ================================================================
# 3. TRAIN-TEST SPLIT
# ================================================================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ================================================================
# 4. NORMALIZATION
# ================================================================

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ================================================================
# 5. TRAIN MODEL
# ================================================================

model = LogisticRegression(max_iter=200)
model.fit(X_train_scaled, y_train)

# ================================================================
# 6. PREDICTION & METRICS
# ================================================================

y_pred = model.predict(X_test_scaled)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)

print("\n========== MODEL PERFORMANCE ==========")
print(f"✔ Accuracy: {accuracy * 100:.2f}%")
print(f"✔ Precision: {precision:.2f}")
print(f"✔ Recall: {recall:.2f}")
print(f"✔ F1-Score: {f1:.2f}")

# ================================================================
# 7. SAVE MODEL
# ================================================================

joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("\n🎉 FINAL MODEL AND SCALER SAVED SUCCESSFULLY!")
print("➡ model.pkl")
print("➡ scaler.pkl")
