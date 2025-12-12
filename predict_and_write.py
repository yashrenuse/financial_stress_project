# predict_and_write.py
import pandas as pd
import joblib
from fetch_data import fetch_sheet_data
from process_data import process_data
from stress_score import compute_stress_score
from config import SPREADSHEET_ID, CREDENTIALS_FILE
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
PRED_SHEET = "Predictions"


# ---------------------------------------------------
# Get Google Sheets API service
# ---------------------------------------------------
def get_service():
    creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
    return build("sheets", "v4", credentials=creds)


# ---------------------------------------------------
# Ensure Predictions sheet exists
# ---------------------------------------------------
def ensure_prediction_sheet(service):
    ss = service.spreadsheets().get(spreadsheetId=SPREADSHEET_ID).execute()
    sheets = [s["properties"]["title"] for s in ss.get("sheets", [])]

    if PRED_SHEET not in sheets:
        body = {"requests": [{"addSheet": {"properties": {"title": PRED_SHEET}}}]}
        service.spreadsheets().batchUpdate(
            spreadsheetId=SPREADSHEET_ID, body=body
        ).execute()


# ---------------------------------------------------
# Append rows into Google Sheets
# ---------------------------------------------------
def append_rows(rows):
    service = get_service()
    ensure_prediction_sheet(service)

    body = {"values": rows}
    service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=f"{PRED_SHEET}!A1",
        valueInputOption="RAW",
        insertDataOption="INSERT_ROWS",
        body=body,
    ).execute()


# ---------------------------------------------------
# CIBIL score → Risk category mapping
# ---------------------------------------------------
def cibil_level(c):
    if c >= 750:
        return "Very Low"
    elif c >= 700:
        return "Low"
    elif c >= 650:
        return "Medium"
    elif c >= 550:
        return "High"
    return "Very High"


# ---------------------------------------------------
# Combine model risk + CIBIL risk → Final risk
# ---------------------------------------------------
def combine(model_risk, cibil_risk):

    # HIGH risk handling
    if model_risk == "High" and cibil_risk in ["High", "Very High"]:
        return "Very High"

    # Model medium + very high CIBIL
    if model_risk == "Medium" and cibil_risk == "Very High":
        return "High"

    # Model low + bad CIBIL
    if model_risk == "Low" and cibil_risk in ["High", "Very High"]:
        return "Medium"

    # Model high + good CIBIL
    if model_risk == "High" and cibil_risk in ["Low", "Very Low"]:
        return "Medium"

    # Model low + good CIBIL
    if model_risk == "Low" and cibil_risk in ["Low", "Very Low"]:
        return "Very Low"

    return model_risk


# ---------------------------------------------------
# Generate explanation text per user
# ---------------------------------------------------
def explanation(row, model_risk, cibil, final_risk):
    r = []

    # EMI %
    emi = row.get("emi_percentage", 0)
    if emi >= 4:
        r.append("Very high EMI burden (>60% of income)")
    elif emi == 3:
        r.append("High EMI burden (40–60%)")
    elif emi == 2:
        r.append("Moderate EMI burden")
    else:
        r.append("Low EMI burden")

    # Emergency fund
    ef = row.get("emergency_months", 0)
    if ef == 0:
        r.append("No emergency fund available")
    elif ef < 3:
        r.append("Small emergency fund (<3 months)")
    else:
        r.append("Strong emergency fund")

    # Missed EMI
    if row.get("missed_emi", 0) >= 1:
        r.append("Missed EMIs in past year")

    # Job security
    if row.get("job_security", 3) <= 2:
        r.append("Low job stability")

    # CIBIL explanation
    if cibil >= 750:
        c_txt = "Excellent credit score"
    elif cibil >= 700:
        c_txt = "Good credit score"
    elif cibil >= 650:
        c_txt = "Average credit score"
    elif cibil >= 550:
        c_txt = "Poor credit score"
    else:
        c_txt = "Very poor credit score"

    # Improvement suggestions
    improvement = """
Suggested Financial Improvements:
• Build 3+ months emergency fund
• Reduce EMI burden if possible
• Avoid unnecessary purchases
• Track monthly expenses regularly
• Improve credit history by timely EMI payments
""".strip()

    return f"""
Model Risk: {model_risk}
CIBIL Score: {cibil} ({c_txt})
Final Risk: {final_risk}

Reasons:
• {'\n• '.join(r)}

{improvement}
""".strip()


# ---------------------------------------------------
# MAIN RUN FUNCTION (runs once)
# ---------------------------------------------------
def run_once():
    print("FETCHING DATA...")
    df = fetch_sheet_data()

    if df.empty:
        print("NO DATA FOUND.")
        return

    print("PROCESSING DATA...")
    df = process_data(df)

    print("ADDING STRESS SCORE...")
    df["stress_score"] = df.apply(compute_stress_score, axis=1)

    print("LOADING MODEL...")
    model = joblib.load("model.pkl")

    feature_order = [
        "age", "income", "emi_percentage", "emergency_months",
        "job_security", "medical_emergency", "savings_trend",
        "missed_emi", "credit_card_dependence", "other_loans",
        "unnecessary_purchases", "expenses_growing",
        "emergency_10000", "stress_score"
    ]

    X = df[feature_order].fillna(0)

    print("PREDICTING...")
    prob = model.predict_proba(X)[:, 1]

    rows = []
    for i, r in df.iterrows():
        timestamp = r.get("Timestamp", "")
        email = r.get("email", "")
        stress = int(r.get("stress_score", 0))
        cibil = int(r.get("cibil_score", 700))

        p = round(float(prob[i]) * 100, 2)

        # Model risk
        model_risk = "Low" if p < 20 else ("Medium" if p < 50 else "High")

        # CIBIL risk
        c_risk = cibil_level(cibil)

        # Final risk
        final_risk = combine(model_risk, c_risk)

        # Long explanation
        exp = explanation(r, model_risk, cibil, final_risk)

        rows.append([
            timestamp, email, stress, cibil, p,
            model_risk, final_risk, exp
        ])

    print("WRITING...")
    header = [
        "Timestamp", "Email", "Stress_Score", "CIBIL_Score",
        "Default_Probability", "Model_Risk", "Final_Risk", "Explanation"
    ]

    append_rows([header])
    append_rows(rows)

    print("DONE! WRITTEN", len(rows), "ROWS.")


# ---------------------------------------------------
# RUN SCRIPT
# ---------------------------------------------------
if __name__ == "__main__":
    run_once()
