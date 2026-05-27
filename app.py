from flask import Flask, jsonify, request, render_template, redirect, url_for, session
import json
from functools import wraps  

app = Flask(__name__)
app.secret_key = "your_secret_key_here"  

# Load bus data from JSON
def load_data():
    with open("buses.json", "r") as file:
        return json.load(file)

buses = load_data()

# Load user credentials from JSON
def load_users():
    with open("users.json", "r") as file:
        return json.load(file)["users"]

# ===================== LOGIN SYSTEM =====================
@app.route("/", methods=["GET", "POST"])
def login():
    if "user" in session:  
        return redirect(url_for("home"))  # Redirect to home after login

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        users = load_users()

        for user in users:
            if user["username"] == username and user["password"] == password:
                session["user"] = username
                return redirect(url_for("home"))  # Redirect to home after login

        return render_template("login.html", error="Invalid username or password")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

# ===================== LOGIN REQUIRED DECORATOR =====================
def login_required(f):
    @wraps(f)  
    def decorated_function(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function

# ===================== HOME PAGE AFTER LOGIN =====================
@app.route("/home")
@login_required
def home():
    return render_template("home.html", username=session["user"])  # Show main page after login

# ===================== PROTECTED ROUTES (Require Login) =====================
@app.route("/contact")
@login_required
def contact():
    return render_template("contact.html")

@app.route("/search")
@login_required
def search():
    return render_template("search.html")

@app.route("/display")
@login_required
def display():
    return render_template("display.html")

@app.route("/about")
@login_required
def about():
    return render_template("about.html")

# ===================== API ROUTES (Require Login) =====================
@app.route("/api/buses", methods=["GET"])
@login_required
def get_buses():
    return jsonify(buses)

@app.route("/api/buses/<bus_number>", methods=["GET"])
@login_required
def get_bus_by_number(bus_number):
    bus = next((b for b in buses if b["busNumber"] == bus_number), None)
    return jsonify(bus) if bus else jsonify({"error": "Bus not found"}), 404

@app.route("/api/buses/area/<area>", methods=["GET"])
@login_required
def get_buses_by_area(area):
    result = [b for b in buses if area.lower() in [stop.lower() for stop in b["stops"]]]
    return jsonify(result) if result else jsonify({"error": "No buses found for this area"}), 404

if __name__ == "__main__":
    app.run(debug=True)