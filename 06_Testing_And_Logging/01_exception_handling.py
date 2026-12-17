
import sqlite3

try:

    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    print("===== ADD TRANSACTION =====")

    title = input("Enter transaction name: ")

    if title == "":
        raise ValueError("Transaction name cannot be empty!")

    amount = float(input("Enter amount: "))

    if amount <= 0:
        raise ValueError("Amount must be greater than zero!")

    category = input("Enter category: ")

    transaction_type = input("Enter type (Income/Expense): ")

    if transaction_type.lower() not in ["income", "expense"]:
        raise ValueError("Invalid transaction type!")

    date = input("Enter date (YYYY-MM-DD): ")

    cursor.execute("""
        INSERT INTO expenses
        (title, amount, category, type, date)
        VALUES (?, ?, ?, ?, ?)
    """, (
        title,
        amount,
        category,
        transaction_type.capitalize(),
        date
    ))

    connection.commit()

    print("Transaction added successfully!")

except ValueError as error:
    print("Input Error:", error)

except sqlite3.Error as error:
    print("Database Error:", error)

finally:
    if "connection" in locals():
        connection.close()

    print("Database connection closed!")
