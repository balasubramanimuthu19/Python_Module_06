
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

# Get category-wise expenses
cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    WHERE type = 'Expense'
    GROUP BY category
""")

records = cursor.fetchall()

print("\n===== CATEGORY-WISE EXPENSE REPORT =====")

if records:
    for record in records:
        print(record[0], ":", "Rs.", record[1])
else:
    print("No expense records found!")

connection.close()
