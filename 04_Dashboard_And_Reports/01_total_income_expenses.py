
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

# Calculate total income
cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE type = 'Income'
""")

total_income = cursor.fetchone()[0]

# Calculate total expenses
cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    WHERE type = 'Expense'
""")

total_expenses = cursor.fetchone()[0]

# Handle empty database
if total_income is None:
    total_income = 0

if total_expenses is None:
    total_expenses = 0

# Calculate balance
balance = total_income - total_expenses

# Display report
print("\n===== FINANCIAL DASHBOARD =====")
print("Total Income: Rs.", total_income)
print("Total Expenses: Rs.", total_expenses)
print("Remaining Balance: Rs.", balance)

connection.close()
