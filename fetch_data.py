from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
import pandas as pd
from config import SPREADSHEET_ID, CREDENTIALS_FILE, READ_RANGE

def fetch_sheet_data():
    SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
    creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)

    service = build("sheets", "v4", credentials=creds)
    sheet = service.spreadsheets()

    result = sheet.values().get(
        spreadsheetId=SPREADSHEET_ID,
        range=READ_RANGE
    ).execute()

    values = result.get("values", [])

    if not values:
        print("No data found.")
        return pd.DataFrame()

    headers = values[0]
    rows = values[1:]
    df = pd.DataFrame(rows, columns=headers)

    return df

if __name__ == "__main__":
    df = fetch_sheet_data()
    print(df.head())
