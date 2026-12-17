
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

print("===== EXPENSE MANAGEMENT =====")
print("1. Update Transaction")
print("2. Delete Transaction")

choice = input("Enter your choice: ")

# Update transaction
if choice == "1":

    expense_id = int(input("Enter transaction ID: "))

    new_title = input("Enter new title: ")
    new_amount = float(input("Enter new amount: "))
    new_category = input("Enter new category: ")

    cursor.execute("""
        UPDATE expenses
        SET title = ?, amount = ?, category = ?
        WHERE id = ?
    """, (new_title, new_amount, new_category, expense_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("Transaction updated successfully!")
    else:
        print("Transaction ID not found!")

# Delete transaction
elif choice == "2":

    expense_id = int(input("Enter transaction ID: "))

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Transaction deleted successfully!")
    else:
        print("Transaction ID not found!")

else:
    print("Invalid choice!")

connection.close()
