"""
whatsapp_auto_gui.py
--------------------
Simulates WhatsApp message automation using PyAutoGUI.
Reads phone numbers & messages from Excel, then automates typing/pasting.
⚠️ Semi-auto version: User presses ENTER in WhatsApp manually to send each message.
"""

import time
import pyautogui
import pyperclip
from extract_excel_data_local import read_excel_data  # reuse your existing module

# =============== CONFIGURATION ==================
EXCEL_FILE = "sample.xlsx"

# Coordinates — update these before running
SEARCH_BAR_COORDS = (301, 151)        # example: WhatsApp search bar
MESSAGE_BOX_COORDS = (900, 984)       # example: message box
AFTER_PASTE_CLICK_COORDS = (306, 249) #  new coordinate (e.g., click after pasting)
DELAY_BETWEEN_ACTIONS = 1.5           # seconds between each step
# =================================================


def send_messages(data):
    print("🚀 Starting WhatsApp automation (semi-auto mode)...")
    print("⏳ Waiting 5 seconds — switch to WhatsApp window...")
    time.sleep(5)  # wait automatically, no need for Enter

    for i, entry in enumerate(data, start=1):
        phone = entry["phone"]
        message = entry["message"]

        print(f"\n[{i}] Processing: {phone}")

        # Step 1: Click search bar
        pyautogui.click(*SEARCH_BAR_COORDS)
        time.sleep(DELAY_BETWEEN_ACTIONS)

        # Step 2: Type phone number
        pyautogui.write(str(phone))
        time.sleep(DELAY_BETWEEN_ACTIONS)

        # Step 3: Press Enter (open chat)
        pyautogui.press("enter")
        time.sleep(DELAY_BETWEEN_ACTIONS)

        # Step 6: Click another coordinate (optional, e.g. move focus)
        pyautogui.click(*AFTER_PASTE_CLICK_COORDS)
        time.sleep(0.5)

        # Step 4: Click message box
        pyautogui.click(*MESSAGE_BOX_COORDS)
        time.sleep(0.5)

        # Step 5: Copy and paste message
        pyperclip.copy(message)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.5)


        pyautogui.press("enter")
        time.sleep(DELAY_BETWEEN_ACTIONS)



        print("✅ Message pasted. Press ENTER manually to send.")
        print("⏳ Waiting before next contact...")
        time.sleep(DELAY_BETWEEN_ACTIONS + 1)

    print("\n🎉 All messages processed. Done!")


if __name__ == "__main__":
    data = read_excel_data(EXCEL_FILE)
    if not data:
        print("❌ No data found in Excel file.")
    else:
        print(f"📋 Loaded {len(data)} contacts.")
        print("🪄 You have 5 seconds to open WhatsApp before automation starts...")
        send_messages(data)
