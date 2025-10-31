"""
whatsapp_auto_gui_gsheet.py
--------------------
Simulates WhatsApp message automation using PyAutoGUI.
Reads phone numbers & messages directly from Google Sheets.
⚠️ Semi-auto version: Automatically sends messages (you can pause anytime).
"""

import time
import pyautogui
import pyperclip
from extract_google_sheet_data import read_google_sheet  # 👈 using your GSheet module

# =============== CONFIGURATION ==================
SHEET_ID = "1IsbJCGG7iGsEEG8zt-YV30uCsYzvHdCJwf99ojLLA8E"  # Replace with your Sheet ID
WORKSHEET_NAME = "Sheet1"
CREDENTIALS_FILE = "credentials.json"

SEARCH_BAR_COORDS = (301, 151)        # example: WhatsApp search bar
MESSAGE_BOX_COORDS = (900, 984)       # example: message box
AFTER_PASTE_CLICK_COORDS = (306, 249) # coordinate to click after pasting
DELAY_BETWEEN_ACTIONS = 1.5           # seconds between actions
# =================================================


def send_messages(data):
    print("🚀 Starting WhatsApp automation (Google Sheet version)...")
    print("⏳ Waiting 5 seconds — switch to WhatsApp window...")
    time.sleep(5)

    for i, entry in enumerate(data, start=1):
        phone = entry["phone"]
        message = entry["message"]

        print(f"\n[{i}] Sending to: {phone}")

        # Step 1: Click search bar
        pyautogui.click(*SEARCH_BAR_COORDS)
        time.sleep(DELAY_BETWEEN_ACTIONS)

        # Step 2: Type phone number
        pyautogui.write(str(phone))
        time.sleep(DELAY_BETWEEN_ACTIONS)

        # Step 3: Press Enter to open chat
        pyautogui.press("enter")
        time.sleep(DELAY_BETWEEN_ACTIONS)

        # Step 4: Click optional area (to focus)
        pyautogui.click(*AFTER_PASTE_CLICK_COORDS)
        time.sleep(0.5)

        # Step 5: Click message box
        pyautogui.click(*MESSAGE_BOX_COORDS)
        time.sleep(0.5)

        # Step 6: Paste message
        pyperclip.copy(message)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.5)

        # Step 7: Send message
        pyautogui.press("enter")
        time.sleep(DELAY_BETWEEN_ACTIONS)

        print("✅ Message sent.")
        print("⏳ Waiting before next contact...")
        time.sleep(DELAY_BETWEEN_ACTIONS + 1)

    print("\n🎉 All messages processed. Done!")


if __name__ == "__main__":
    print("📋 Fetching data from Google Sheet...")
    data = read_google_sheet(SHEET_ID, WORKSHEET_NAME, CREDENTIALS_FILE)

    if not data:
        print("❌ No data found or Google Sheet read failed.")
    else:
        print(f"✅ Loaded {len(data)} contacts from Google Sheet.")
        print("🪄 You have 5 seconds to open WhatsApp before automation starts...")
        send_messages(data)
