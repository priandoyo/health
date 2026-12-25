from datetime import datetime
from zoneinfo import ZoneInfo

from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)

# Allow frontend applications to access this API.
# For this learning exercise, allow requests from any origin.
CORS(app)


# Shared utility: Get current Jakarta time
def get_current_time():
    return datetime.now(ZoneInfo("Asia/Jakarta"))


# API 1: Greeting
def greeting(name):
    now = get_current_time()

    if now.hour < 12:
        message = "Good morning"
    elif now.hour < 18:
        message = "Good afternoon"
    else:
        message = "Good night"

    return {
        "name": name,
        "greeting": f"Hello {name}, {message}!",
        "current_time": now.strftime("%A %d %B %H:%M"),
        "timezone": "Asia/Jakarta"
    }


# API 2: Calculate Age
def calculate_age(year):
    current_year = get_current_time().year
    age = current_year - year

    return {
        "birth_year": year,
        "age": age,
        "message": f"You are {age} years old."
    }


# API 3: Calculate Ideal Weight
def calculate_ideal_weight(height):
    height_m = height / 100

    bmi = 22
    ideal_weight = bmi * (height_m ** 2)

    return {
        "height_cm": height,
        "reference_bmi": bmi,
        "ideal_weight_kg": round(ideal_weight, 1)
    }


# REST API 1: Greeting Endpoint
@app.route("/api/greeting", methods=["POST"])
def greeting_api():

    data = request.get_json(silent=True) or {}
    name = data.get("name")

    if not isinstance(name, str) or not name.strip():
        return jsonify({
            "error": "Please provide a non-empty name."
        }), 400

    result = greeting(name.strip())

    return jsonify(result)


# REST API 2: Age Endpoint
@app.route("/api/age", methods=["POST"])
def age_api():

    data = request.get_json(silent=True) or {}

    try:
        year_value = data["year"]

        if isinstance(year_value, bool):
            raise ValueError

        year = int(year_value)
        current_year = get_current_time().year

        if year < 1 or year > current_year:
            raise ValueError

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Please provide a valid birth year."
        }), 400

    result = calculate_age(year)

    return jsonify(result)


# REST API 3: Ideal Weight Endpoint
@app.route("/api/ideal-weight", methods=["POST"])
def ideal_weight_api():

    data = request.get_json(silent=True) or {}

    try:
        height_value = data["height"]

        if isinstance(height_value, bool):
            raise ValueError

        height = float(height_value)

        if not 50 <= height <= 250:
            raise ValueError

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Please provide a valid height in cm (50 to 250)."
        }), 400

    result = calculate_ideal_weight(height)

    return jsonify(result)


# Health Check Endpoint
@app.route("/api/health", methods=["GET"])
def health_check():

    return jsonify({
        "application": "Personal Health Assistant API",
        "status": "ok",
        "timezone": "Asia/Jakarta"
    })


# Main Application
if __name__ == "__main__":

    print("================================")
    print("   PERSONAL HEALTH ASSISTANT API")
    print("================================")
    print("Running on port 8080")

    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False
    )
