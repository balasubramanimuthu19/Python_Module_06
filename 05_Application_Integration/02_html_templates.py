
from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Dashboard page
@app.route("/dashboard")
def dashboard():

    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    connection.close()

    return render_template(
        "dashboard.html",
        expenses=records
    )

if __name__ == "__main__":
    app.run(debug=True)
