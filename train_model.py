import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from stress_score import compute_stress_score

# ==============================
# 1. LOAD TRAINING DATA
# ==============================
df = pd.read_csv("Data/financial_stress_loan_default_dataset_5000.csv")

# ==============================
# 2. COMPUTE STRESS SCORE (IMPORTANT!)
# ==============================
df["stress_score"] = df.apply(compute_stress_score, axis=1)

# ==============================
# 3. SELECT FEATURES
# ==============================
FEATURES = [
    "age", "income", "emi_percentage", "emergency_months",
    "job_security", "medical_emergency", "savings_trend",
    "missed_emi", "credit_card_dependence", "other_loans",
    "unnecessary_purchases", "expenses_growing",
    "emergency_10000", "stress_score"
]

TARGET = "default"

X = df[FEATURES].fillna(0)
y = df[TARGET]

# ==============================
# 4. TRAIN–TEST SPLIT
# ==============================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ==============================
# 5. SCALE DATA
# ==============================
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ==============================
# 6. TRAIN LOGISTIC REGRESSION MODEL
# ==============================
model = LogisticRegression(max_iter=2000)
model.fit(X_train_scaled, y_train)

# ==============================
# 7. EVALUATE MODEL
# ==============================
y_pred = model.predict(X_test_scaled)

acc = accuracy_score(y_test, y_pred)
prec = precision_score(y_test, y_pred, zero_division=0)
rec = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)

print("\n========== MODEL PERFORMANCE ==========")
print(f"Accuracy: {acc * 100:.2f}%")
print(f"Precision: {prec:.2f}")
print(f"Recall: {rec:.2f}")
print(f"F1-Score: {f1:.2f}")

# ==============================
# 8. SAVE MODEL + SCALER
# ==============================
joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("\n✓ FINAL MODEL AND SCALER SAVED SUCCESSFULLY!")
print("→ model.pkl")
print("→ scaler.pkl")
