# auto_pipeline.py
import time
import os
import pandas as pd
from predict_and_write import run_once
from fetch_data import fetch_sheet_data
from config import SPREADSHEET_ID

STATE_FILE = "last_row_index.txt"

def get_last_index():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                return int(f.read().strip())
        except:
            return 0
    return 0

def set_last_index(idx):
    with open(STATE_FILE, "w") as f:
        f.write(str(int(idx)))

def run_loop(poll_interval_seconds=60):
    print("Auto pipeline started. Poll interval:", poll_interval_seconds, "seconds.")
    while True:
        df = fetch_sheet_data()
        last = get_last_index()
        total = len(df)
        if total > last:
            print(f"Found {total - last} new responses (processing).")
            # we will run prediction on all rows (for simplicity) - the predict script appends rows
            run_once()
            set_last_index(total)
        else:
            print("No new responses.")
        time.sleep(poll_interval_seconds)

if __name__ == "__main__":
    run_loop()
