
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

while True:

    print("\n===== EXPENSE DATABASE =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add expense
    if choice == "1":

        title = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        expense_type = input("Enter type (Income/Expense): ")
        date = input("Enter date (YYYY-MM-DD): ")

        cursor.execute("""
        INSERT INTO expenses
        (title, amount, category, type, date)
        VALUES (?, ?, ?, ?, ?)
        """, (title, amount, category, expense_type, date))

        connection.commit()

        print("Expense added successfully!")

    # View expenses
    elif choice == "2":

        cursor.execute("SELECT * FROM expenses")
        records = cursor.fetchall()

        print("\n===== ALL TRANSACTIONS =====")

        for record in records:
            print(record)

        if not records:
            print("No records found.")

    # Delete expense
    elif choice == "3":

        expense_id = int(input("Enter expense ID to delete: "))

        cursor.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Expense deleted successfully!")
        else:
            print("Expense ID not found.")

    # Exit
    elif choice == "4":
        print("Exiting database application...")
        break

    else:
        print("Invalid choice! Try again.")

connection.close()
