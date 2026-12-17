
import sqlite3
import os

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "expenses.db")

# Connect to database
connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()

# Calculate total income
cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE type = 'Income'
""")

income = cursor.fetchone()[0] or 0

# Calculate total expenses
cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE type = 'Expense'
""")

expenses = cursor.fetchone()[0] or 0

# Calculate balance
balance = income - expenses

print("\n===== FINANCIAL REPORT =====")
print("Total Income: Rs.", income)
print("Total Expenses: Rs.", expenses)
print("Remaining Balance: Rs.", balance)


# Category-wise report
cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    WHERE type = 'Expense'
    GROUP BY category
""")

records = cursor.fetchall()

print("\n===== CATEGORY-WISE REPORT =====")

if records:
    for record in records:
        print(record[0], ": Rs.", record[1])
else:
    print("No expense records found!")


# Monthly report
month = input("\nEnter month (YYYY-MM): ")

cursor.execute("""
    SELECT title, amount, category, date
    FROM expenses
    WHERE type = 'Expense'
    AND date LIKE ?
""", (month + "%",))

monthly_records = cursor.fetchall()

print("\n===== MONTHLY EXPENSE REPORT =====")

if monthly_records:
    for record in monthly_records:
        print(
            "Title:", record[0],
            "| Amount:", record[1],
            "| Category:", record[2],
            "| Date:", record[3]
        )
else:
    print("No expenses found for this month!")

connection.close()

print("\nReport generated successfully!")
