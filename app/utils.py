import os
import requests
import gspread
from oauth2client.service_account import ServiceAccountCredentials

# 🔁 1. Reverse geocode coordinates to get human-readable address
def reverse_geocode(lat, lng):
    api_key = os.getenv("GOOGLE_MAPS_API_KEY")
    if not api_key:
        raise Exception("GOOGLE_MAPS_API_KEY not found in environment")

    url = f"https://maps.googleapis.com/maps/api/geocode/json?latlng={lat},{lng}&key={api_key}"
    response = requests.get(url)
    if response.status_code == 200:
        results = response.json().get('results')
        if results:
            return results[0]['formatted_address']
    return "Unknown Location"

# 📤 2. Send the data to Google Sheets
def send_to_google_sheets(data):
    try:
        scope = [
            "https://spreadsheets.google.com/feeds",
            "https://www.googleapis.com/auth/spreadsheets",
            "https://www.googleapis.com/auth/drive"
        ]
        creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
        client = gspread.authorize(creds)

        # Open the spreadsheet by name (must match your Sheet's name exactly)
        sheet = client.open("Displacement Data").sheet1

        # Append data as a new row
        sheet.append_row([
            data.get("name", ""),
            data.get("phone", ""),
            data.get("latitude", ""),
            data.get("longitude", ""),
            data.get("address", ""),
            data.get("photo_filename", "")
        ])
        print("✅ Data sent to Google Sheets.")
    except Exception as e:
        print("❌ Error sending to Google Sheets:", e)
