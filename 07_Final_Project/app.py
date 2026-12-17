
from flask import Flask, request, redirect, render_template_string
import sqlite3
import os

app = Flask(__name__)

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "expenses.db")


# Database connection
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            type TEXT NOT NULL,
            date TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


create_table()



# HTML page
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Personal Expense Tracker</title>
    <style>
        body {
            font-family: Arial;
            background: #f0f4f8;
            padding: 30px;
        }

        .container {
            max-width: 900px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 10px;
        }

        h1, h2 {
            color: #2563eb;
        }

        input, select, button {
            padding: 10px;
            margin: 5px;
        }

        button {
            background: #2563eb;
            color: white;
            border: none;
            cursor: pointer;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }

        th, td {
            padding: 10px;
            border: 1px solid #ddd;
            text-align: left;
        }

        th {
            background: #2563eb;
            color: white;
        }

        .summary {
            background: #eaf1ff;
            padding: 15px;
            margin: 10px 0;
            border-radius: 8px;
        }
    </style>
</head>

<body>
<div class="container">

    <h1>Personal Expense Tracker</h1>

    <h2>Financial Dashboard</h2>

    <div class="summary">
        <p>Total Income: Rs. {{ income }}</p>
        <p>Total Expenses: Rs. {{ expenses }}</p>
        <h3>Balance: Rs. {{ balance }}</h3>
    </div>

    <h2>Add Transaction</h2>

    <form method="POST" action="/add">

        <input type="text" name="title"
               placeholder="Transaction Name" required>

        <input type="number" name="amount"
               placeholder="Amount" min="0.01"
               step="0.01" required>

        <input type="text" name="category"
               placeholder="Category" required>

        <select name="type">
            <option value="Income">Income</option>
            <option value="Expense">Expense</option>
        </select>

        <input type="date" name="date" required>

        <button type="submit">Add Transaction</button>

    </form>

    <h2>All Transactions</h2>

    <table>
        <tr>
            <th>ID</th>
            <th>Title</th>
            <th>Amount</th>
            <th>Category</th>
            <th>Type</th>
            <th>Date</th>
            <th>Action</th>
        </tr>

        {% for item in records %}
        <tr>
            <td>{{ item['id'] }}</td>
            <td>{{ item['title'] }}</td>
            <td>Rs. {{ item['amount'] }}</td>
            <td>{{ item['category'] }}</td>
            <td>{{ item['type'] }}</td>
            <td>{{ item['date'] }}</td>
            <td>
                <a href="/edit/{{ item['id'] }}">Edit</a>
                |
                <a href="/delete/{{ item['id'] }}"
                   onclick="return confirm('Delete this transaction?')">
                   Delete
                </a>
            </td>
        </tr>
        {% endfor %}

    </table>

</div>
</body>
</html>
"""


# Home page and dashboard
@app.route("/")
def home():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY id DESC")
    records = cursor.fetchall()

    cursor.execute("""
        SELECT SUM(amount) FROM expenses
        WHERE type = 'Income'
    """)
    income = cursor.fetchone()[0] or 0

    cursor.execute("""
        SELECT SUM(amount) FROM expenses
        WHERE type = 'Expense'
    """)
    expenses = cursor.fetchone()[0] or 0

    connection.close()

    balance = income - expenses

    return render_template_string(
        HTML,
        records=records,
        income=income,
        expenses=expenses,
        balance=balance
    )


# Add transaction
@app.route("/add", methods=["POST"])
def add_expense():

    title = request.form["title"].strip()
    amount = float(request.form["amount"])
    category = request.form["category"].strip()
    transaction_type = request.form["type"]
    date = request.form["date"]

    if not title or not category or amount <= 0:
        return "Invalid transaction details!", 400

    if transaction_type not in ["Income", "Expense"]:
        return "Invalid transaction type!", 400

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO expenses
        (title, amount, category, type, date)
        VALUES (?, ?, ?, ?, ?)
    """, (title, amount, category, transaction_type, date))

    connection.commit()
    connection.close()

    return redirect("/")


# Update transaction
@app.route("/edit/<int:expense_id>", methods=["GET", "POST"])
def edit_expense(expense_id):

    connection = get_connection()
    cursor = connection.cursor()

    if request.method == "POST":

        title = request.form["title"].strip()
        amount = float(request.form["amount"])
        category = request.form["category"].strip()

        cursor.execute("""
            UPDATE expenses
            SET title = ?, amount = ?, category = ?
            WHERE id = ?
        """, (title, amount, category, expense_id))

        connection.commit()
        connection.close()

        return redirect("/")

    cursor.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    )

    record = cursor.fetchone()
    connection.close()

    if record is None:
        return "Transaction not found!", 404

    return f"""
        <h2>Update Transaction</h2>

        <form method="POST">
            <input name="title" value="{record['title']}" required>
            <input name="amount" type="number"
                   step="0.01" min="0.01"
                   value="{record['amount']}" required>
            <input name="category"
                   value="{record['category']}" required>
            <button type="submit">Update</button>
        </form>
    """


# Delete transaction
@app.route("/delete/<int:expense_id>")
def delete_expense(expense_id):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()
    connection.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
