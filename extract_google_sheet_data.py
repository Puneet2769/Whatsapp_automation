"""
extract_google_sheet_data.py
----------------------------
Reads phone numbers and messages from a Google Sheet.
Column A: Phone Number
Column B: Message
"""

import gspread
from google.oauth2.service_account import Credentials

def read_google_sheet(sheet_id, worksheet_name, credentials_file):
    """Reads phone numbers and messages from a Google Sheet."""
    try:
        # Define the scope of access
        scopes = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

        # Authenticate with credentials
        creds = Credentials.from_service_account_file(credentials_file, scopes=scopes)
        client = gspread.authorize(creds)

        # Open the sheet
        sheet = client.open_by_key(sheet_id)
        worksheet = sheet.worksheet(worksheet_name)

        # Get all values
        data = worksheet.get_all_values()

        # Skip header row
        extracted = []
        for row in data[1:]:
            if len(row) >= 2 and row[0] and row[1]:
                extracted.append({"phone": row[0], "message": row[1]})

        return extracted

    except Exception as e:
        print(f"⚠️ Error reading Google Sheet: {e}")
        return []


if __name__ == "__main__":
    # Example inputs — replace with your own
    SHEET_ID = "1IsbJCGG7iGsEEG8zt-YV30uCsYzvHdCJwf99ojLLA8E"  # found in your Google Sheet URL
    WORKSHEET_NAME = "Sheet1"         # your tab name
    CREDENTIALS_FILE = "credentials.json"

    extracted_data = read_google_sheet(SHEET_ID, WORKSHEET_NAME, CREDENTIALS_FILE)

    if extracted_data:
        print("\n✅ Extracted Data from Google Sheet:\n")
        for entry in extracted_data:
            print(f"📞 {entry['phone']} → {entry['message']}")
    else:
        print("No data found.")
