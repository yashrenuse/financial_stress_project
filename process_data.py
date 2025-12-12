import pandas as pd

# -------------------------------------------------------
# CLEAN COLUMN NAMES
# -------------------------------------------------------
def clean_column_names(df):

    clean_cols = {}
    for c in df.columns:
        new_c = (
            c.replace("\u00a0", " ")
             .replace("\t", " ")
             .replace("\n", " ")
             .strip()
        )
        while "  " in new_c:
            new_c = new_c.replace("  ", " ")
        clean_cols[c] = new_c

    df = df.rename(columns=clean_cols)

    mapping = {
        "Full Name": "full_name",
        "Email Address": "email",
        "Age (in years)": "age",
        "Occupation": "occupation",
        "Monthly Household Income": "income",
        "Monthly total EMIs you pay (if no EMI ENTER 0)": "emi_amount",
        "Do you have an emergency fund?": "emergency_fund",
        "If yes, how many months of expenses can your emergency fund cover?": "emergency_months",
        "Has your savings increased, decreased, or stayed the same in the last 6 months?": "savings_trend",
        "Have you missed any EMI or bill payments in the past 12 months?": "missed_emi",
        "Did you face any medical emergency expense in the last 12 months?": "medical_emergency",
        "How secure is your job?": "job_security",
        "Do you depend on credit cards for basic monthly expenses?": "credit_card_dependence",
        "What percentage of your income goes into EMIs?": "emi_percentage",
        "Other than EMIs, do you have any outstanding loans?": "other_loans",
        "How often do you buy things you don’t actually need?": "unnecessary_purchases",
        "Do you have health insurance?": "health_insurance",
        "Do you keep track of your monthly expenses?": "expense_tracking",
        "Do your expenses feel like they are growing faster than your income?": "expenses_growing",
        "If a sudden ₹10,000 emergency happens, can you manage it?": "emergency_10000",

        # CIBIL variations
        "What is your CIBIL": "cibil_score",
        "What is your CIBIL?": "cibil_score",
        "What is your CIBIL score": "cibil_score",
        "What is your CIBIL score?": "cibil_score",
        "CIBIL Score": "cibil_score"
    }

    df = df.rename(columns=mapping)
    return df


# -------------------------------------------------------
# ENCODING BLOCK — FINAL WORKING MAPPINGS
# -------------------------------------------------------
def encode_values(df):

    df["age"] = pd.to_numeric(df.get("age"), errors="coerce")

    df["income"] = df["income"].map({
        "Less than ₹20,000": 1,
        "₹20,000 – ₹40,000": 2,
        "₹40,001–₹60,000": 3,
        "₹60,001–₹1,00,000": 4,
        "More than ₹1,00,000": 5
    })

    df["emi_amount"] = pd.to_numeric(df.get("emi_amount"), errors="coerce").fillna(0)

    df["emi_percentage"] = df["emi_percentage"].map({
        "0% (I don’t have any EMI)": 0,
        "Less than 20%": 1,
        "20–40%": 2,
        "40–60%": 3,
        "More than 60%": 4
    })

    emergency_map = {
        "0": 0,
        "0 months": 0,
        "1 month": 1,
        "1–2 months": 1,
        "2–3 months": 2,
        "3–4 months": 3,
        "More than 6 months": 6
    }
    df["emergency_months"] = df["emergency_months"].map(emergency_map)
    df["emergency_months"] = pd.to_numeric(df["emergency_months"], errors="coerce").fillna(0)

    def yn(v):
        if isinstance(v, str):
            v = v.strip().lower()
            if v == "yes": return 1
            if v == "no": return 0
        return 0

    df["emergency_fund"] = df["emergency_fund"].apply(yn)
    df["medical_emergency"] = df["medical_emergency"].apply(yn)
    df["health_insurance"] = df["health_insurance"].apply(yn)
    df["expense_tracking"] = df["expense_tracking"].apply(yn)
    df["missed_emi"] = df["missed_emi"].apply(yn)
    df["other_loans"] = df["other_loans"].apply(yn)
    df["credit_card_dependence"] = df["credit_card_dependence"].apply(yn)
    df["expenses_growing"] = df["expenses_growing"].apply(yn)
    df["emergency_10000"] = df["emergency_10000"].apply(yn)

    df["unnecessary_purchases"] = df["unnecessary_purchases"].map({
        "Rarely": 0,
        "Sometimes": 1,
        "Often": 2
    }).fillna(0)

    df["savings_trend"] = df["savings_trend"].map({
        "Increased": 0,
        "Same": 1,
        "Decreased": 2
    }).fillna(1)

    df["job_security"] = pd.to_numeric(df.get("job_security"), errors="coerce").fillna(3)
    df["cibil_score"] = pd.to_numeric(df.get("cibil_score"), errors="coerce").fillna(700)

    return df


def process_data(df):
    df = clean_column_names(df)
    df = encode_values(df)
    return df
