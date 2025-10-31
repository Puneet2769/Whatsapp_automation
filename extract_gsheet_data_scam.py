"""
extract_gsheet_data.py
----------------------
Reads phone numbers and messages from a Google Sheet.
Requires a Google Service Account JSON key file.
"""

import gspread

def read_gsheet_data(sheet_url: str, sheet_name: str = "Sheet1"):
    try:
        # Connect to Google Sheets using service account credentials
        gc = gspread.service_account(filename="service_account.json")  # path to your JSON key file

        # Open the sheet
        sh = gc.open_by_url(sheet_url)
        worksheet = sh.worksheet(sheet_name)

        # Get all records (each row as a dict)
        records = worksheet.get_all_records()

        print(f"✅ Loaded {len(records)} rows from Google Sheet.")
        return records

    except Exception as e:
        print(f"❌ Error reading Google Sheet: {e}")
        return []
