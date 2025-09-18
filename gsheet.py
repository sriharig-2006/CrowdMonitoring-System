# gsheet.py
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# Scope for Sheets + Drive
scope = ["https://spreadsheets.google.com/feeds",
         "https://www.googleapis.com/auth/drive"]

# Authenticate using credentials.json (place the file in project root)
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)

# Open your Google Sheet (change name if needed)
SHEET_NAME = "CrowdMonitoringData"   # <-- change to your sheet name if different
sheet = client.open(SHEET_NAME).sheet1

def log_to_sheet(location, crowd_count):
    """Append timestamp, location, crowd_count to the sheet."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sheet.append_row([now, location, crowd_count])
