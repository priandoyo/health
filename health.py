from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Flask, request, render_template_string

app = Flask(__name__)


# Set local timezone
def get_current_time():
    return datetime.now(ZoneInfo("Asia/Jakarta"))


# Function 1: Greeting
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
        "current_time": now.strftime("%A %d %B %H:%M")
    }


# Function 2: Calculate Age
def calculate_age(year):
    current_year = get_current_time().year
    age = current_year - year

    return {
        "birth_year": year,
        "age": age
    }


# Function 3: Calculate Ideal Weight
def calculate_ideal_weight(height):
    height_m = height / 100

    bmi = 22
    ideal_weight = bmi * (height_m ** 2)

    return {
        "height_cm": height,
        "reference_bmi": bmi,
        "ideal_weight_kg": round(ideal_weight, 1)
    }


# HTML Web Interface
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Personal Health Assistant</title>
    <style>
        body {
            font-family: Arial;
            background: #f0f4f8;
            margin: 40px;
        }

        .container {
            background: white;
            max-width: 500px;
            margin: auto;
            padding: 30px;
            border-radius: 12px;
        }

        h1, h2 {
            text-align: center;
            color: #2563eb;
        }

        input {
            width: 100%;
            padding: 10px;
            margin: 8px 0 15px;
            box-sizing: border-box;
        }

        button {
            width: 100%;
            padding: 12px;
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }

        .result {
            background: #eaf5ff;
            padding: 15px;
            margin-top: 20px;
            border-radius: 8px;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Personal Health Assistant</h1>

    <h2>Personal Information</h2>

    <form method="POST">

        <label>Your Name:</label>
        <input type="text" name="name" required>

        <label>Year of Birth:</label>
        <input type="number" name="year" min="1" max="9999" required>

        <label>Height (cm):</label>
        <input type="number" name="height"
               min="50" max="250" step="0.1" required>

        <button type="submit">Calculate My Health Profile</button>

    </form>

    {% if result %}

    <div class="result">

        <h2>Your Health Profile</h2>

        <h3>{{ result.greeting.greeting }}</h3>

        <p>Right now is {{ result.greeting.current_time }}</p>

        <p>Age: {{ result.age.age }} years old</p>

        <p>Height: {{ result.weight.height_cm }} cm</p>

        <hr>

        <h3>Health Calculation</h3>

        <p>Reference BMI: {{ result.weight.reference_bmi }}</p>

        <p>Ideal Weight:
           {{ result.weight.ideal_weight_kg }} kg</p>

    </div>

    {% endif %}

</div>

</body>
</html>
"""


# Main Web Application
@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        name = request.form["name"].strip()
        year = int(request.form["year"])
        height = float(request.form["height"])

        current_year = get_current_time().year

        if not name or not 1 <= year <= current_year:
            return "Invalid name or birth year", 400

        if not 50 <= height <= 250:
            return "Invalid height", 400

        # Call the three functions
        result = {
            "greeting": greeting(name),
            "age": calculate_age(year),
            "weight": calculate_ideal_weight(height)
        }

    return render_template_string(HTML, result=result)


# Start Web Server
if __name__ == "__main__":

    print("Personal Health Assistant Web App")
    print("Running on port 8080")

    app.run(host="0.0.0.0", port=8080)
