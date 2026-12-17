
from flask import Flask
import sqlite3

app = Flask(__name__)

# Database connection function
def get_connection():
    connection = sqlite3.connect("expenses.db")
    return connection

# Home page
@app.route("/")
def home():
    return "Welcome to Personal Expense Tracker!"

# Display all expenses
@app.route("/expenses")
def view_expenses():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    connection.close()

    result = "<h1>All Transactions</h1>"

    if records:
        for record in records:
            result += f"""
                <p>
                    ID: {record[0]} <br>
                    Title: {record[1]} <br>
                    Amount: Rs. {record[2]} <br>
                    Category: {record[3]} <br>
                    Type: {record[4]} <br>
                    Date: {record[5]}
                </p>
                <hr>
            """
    else:
        result += "<p>No transactions found!</p>"

    return result

if __name__ == "__main__":
    app.run(debug=True)
