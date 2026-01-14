import os
from flask import Flask, request, jsonify, render_template
try:
    from execution.cal_com_client import create_booking
except ImportError:
    from cal_com_client import create_booking

app = Flask(__name__, template_folder='../templates', static_folder='../static')

def process_intake_data(data):
    name = data.get("name") or data.get("full_name") or data.get("Name")
    email = data.get("email") or data.get("Email")
    budget = data.get("budget") or data.get("Budget") or "Not specified"
    vision = data.get("vision") or data.get("Your Vision") or "Not specified"
    event_date = data.get("event_date") or "Not specified"
    event_time = data.get("event_time") or "Not specified"
    event_location = data.get("event_location") or data.get("location") or "Venue TBD"
    
    event_types = data.get("event_type") or data.get("event_types") or []
    other_event = data.get("other_event")
    if other_event and "Other" in event_types:
        event_types = [et if et != "Other" else f"Other ({other_event})" for et in event_types]
    
    event_type_str = ", ".join(event_types) if isinstance(event_types, list) else event_types
    service_level = data.get("service_level") or "Not specified"

    if not all([name, email]):
        return {"status": "error", "message": "Missing Name or Email"}, 400

    description = (
        f"💎 Brand: Pyaar Event Design\n"
        f"💰 Investment: {budget}\n"
        f"🛠️ Service Level: {service_level}\n"
        f"🎈 Celebrating: {event_type_str}\n"
        f"📅 Event Date: {event_date}\n"
        f"🕒 Event Time: {event_time}\n"
        f"📍 Venue: {event_location}\n\n"
        f"✨ Vision:\n{vision}"
    )

    date = data.get("date") or data.get("start_time")
    if date:
        return create_booking(name, email, date, notes=description)
    return {"status": "success", "message": "Intake captured."}, 200

@app.route('/')
def index():
    cal_link = os.getenv("CAL_LINK", "pyaar-design/meeting")
    return render_template('index.html', cal_link=cal_link)

@app.route('/api/submit', methods=['POST'])
def handle_api_submission():
    data = request.json
    result = process_intake_data(data)
    if isinstance(result, tuple): return jsonify(result[0]), result[1]
    return jsonify({"status": "success"}), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.getenv("PORT", 5000)))
