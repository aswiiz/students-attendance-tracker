from flask import Flask, request, jsonify, send_from_directory
from datetime import datetime

app = Flask(__name__)

attendance_data = []

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/mark_attendance", methods=["POST"])
def mark_attendance():
    data = request.json
    record = {
        "name": data["name"],
        "lat": data["lat"],
        "lon": data["lon"],
        "time": datetime.now().strftime("%H:%M:%S")
    }
    attendance_data.append(record)
    return {"status": "Attendance Marked"}

@app.route("/get_attendance")
def get_attendance():
    return jsonify(attendance_data)

if __name__ == "__main__":
    app.run(debug=True)
