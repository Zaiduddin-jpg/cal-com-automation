import os
import requests
from dotenv import load_dotenv

load_dotenv()

def create_booking(name, email, start_time_utc, notes=None):
    api_key = os.getenv("CAL_API_KEY")
    event_type_id = os.getenv("EVENT_TYPE_ID")
    url = f"https://api.cal.com/v2/bookings?apiKey={api_key}"
    headers = {"cal-api-version": "2024-06-11", "Content-Type": "application/json"}
    payload = {
        "eventTypeId": int(event_type_id),
        "start": start_time_utc,
        "responses": {"name": name, "email": email, "notes": notes},
        "timeZone": "UTC",
        "language": "en"
    }
    response = requests.post(url, headers=headers, json=payload)
    return response.json()
