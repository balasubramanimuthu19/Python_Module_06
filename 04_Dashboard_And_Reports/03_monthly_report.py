
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

# Get month from user
month = input("Enter month (YYYY-MM): ")

# Calculate monthly income
cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE type = 'Income'
    AND date LIKE ?
""", (month + "%",))

income = cursor.fetchone()[0]

# Calculate monthly expenses
cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE type = 'Expense'
    AND date LIKE ?
""", (month + "%",))

expenses = cursor.fetchone()[0]

# Handle empty results
if income is None:
    income = 0

if expenses is None:
    expenses = 0

# Calculate balance
balance = income - expenses

# Display report
print("\n===== MONTHLY FINANCIAL REPORT =====")
print("Month:", month)
print("Total Income: Rs.", income)
print("Total Expenses: Rs.", expenses)
print("Remaining Balance: Rs.", balance)

connection.close()
