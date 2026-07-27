from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bus_pass (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        from_city TEXT,
        to_city TEXT,
        bus_type TEXT,
        travel_date TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/book", methods=["POST"])
def book():
    name = request.form["name"]
    email = request.form["email"]
    phone = request.form["phone"]
    from_city = request.form["from_city"]
    to_city = request.form["to_city"]
    bus_type = request.form["bus_type"]
    travel_date = request.form["travel_date"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO bus_pass(name,email,phone,from_city,to_city,bus_type,travel_date) VALUES (?,?,?,?,?,?,?)",
        (name, email, phone, from_city, to_city, bus_type, travel_date)
    )

    conn.commit()
    conn.close()

    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
    