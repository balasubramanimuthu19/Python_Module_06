
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

print("===== ADD NEW TRANSACTION =====")

title = input("Enter transaction name: ")
amount = float(input("Enter amount: "))
category = input("Enter category: ")
transaction_type = input("Enter type (Income/Expense): ")
date = input("Enter date (YYYY-MM-DD): ")

# Validate transaction type
if transaction_type.lower() not in ["income", "expense"]:
    print("Invalid transaction type!")

else:
    cursor.execute("""
        INSERT INTO expenses
        (title, amount, category, type, date)
        VALUES (?, ?, ?, ?, ?)
    """, (title, amount, category, transaction_type.capitalize(), date))

    connection.commit()

    print("\nTransaction added successfully!")

connection.close()
