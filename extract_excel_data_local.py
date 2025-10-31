"""
extract_excel_data.py
---------------------
Reads a local Excel file containing phone numbers and messages.
Column A: Phone Number
Column B: Message
"""

import openpyxl

def read_excel_data(filename):
    """Reads phone numbers and messages from an Excel file."""
    try:
        workbook = openpyxl.load_workbook(filename)
        sheet = workbook.active

        data = []

        # Skip header (start from row 2)
        for row in sheet.iter_rows(min_row=2, values_only=True):
            phone, message = row[0], row[1]
            if phone and message:
                data.append({"phone": str(phone), "message": message})

        workbook.close()
        return data

    except FileNotFoundError:
        print(f"❌ File '{filename}' not found in this folder.")
        return []
    except Exception as e:
        print(f"⚠️ Error reading Excel file: {e}")
        return []


if __name__ == "__main__":
    excel_filename = "sample.xlsx"  # <-- put your Excel file name here
    extracted_data = read_excel_data(excel_filename)

    if extracted_data:
        print("\n✅ Extracted Data:\n")
        for entry in extracted_data:
            print(f"📞 {entry['phone']} → {entry['message']}")
    else:
        print("No data found.")
