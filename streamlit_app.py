# streamlit_app.py
import streamlit as st
import pandas as pd
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
from config import SPREADSHEET_ID, CREDENTIALS_FILE

SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
PREDICTION_SHEET = "Predictions"

def fetch_predictions():
    creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
    service = build("sheets", "v4", credentials=creds)
    rng = f"{PREDICTION_SHEET}!A1:Z1000"
    result = service.spreadsheets().values().get(spreadsheetId=SPREADSHEET_ID, range=rng).execute()
    vals = result.get("values", [])
    if not vals:
        return pd.DataFrame()
    df = pd.DataFrame(vals)
    df.columns = df.iloc[0]
    df = df[1:].reset_index(drop=True)
    return df

st.set_page_config(page_title="Household Financial Stress - Result", layout="centered")
st.title("Household Financial Stress — Personal Result")
st.write("Enter your email below to view your prediction. This shows only your records.")

email = st.text_input("Enter your Email:", "")
if st.button("Show my result"):
    if email.strip() == "":
        st.warning("Please enter your email.")
    else:
        df = fetch_predictions()
        if df.empty:
            st.info("No predictions yet. Please try later.")
        else:
            # normalize email column name (could be Email or Email Address)
            cols = [c.lower() for c in df.columns]
            # find email column
            email_col = None
            for c in df.columns:
                if "email" in c.lower():
                    email_col = c
                    break
            if email_col is None:
                st.error("Email column not found in Predictions sheet.")
            else:
                user_df = df[df[email_col].str.lower() == email.strip().lower()]
                if user_df.empty:
                    st.info("No prediction found for this email. Try again later.")
                else:
                    # show latest record
                    user_df = user_df.tail(5).reset_index(drop=True)
                    for i, row in user_df.iterrows():
                        st.subheader(f"Result #{len(user_df)-i}")
                        st.write(f"**Timestamp:** {row.get('Timestamp','')}")
                        st.write(f"**Stress Score:** {row.get('Stress_Score','')}")
                        st.write(f"**Default Probability:** {row.get('Default_Probability','')}%")
                        st.write(f"**Risk:** {row.get('Risk','')}")
                        st.write(f"**Explanation:** {row.get('Explanation','')}")
                        st.markdown("---")
