
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()

# Get all transactions
cursor.execute("SELECT * FROM expenses")

records = cursor.fetchall()

print("\n===== ALL TRANSACTIONS =====")

if records:
    for record in records:
        print("\nTransaction ID:", record[0])
        print("Title:", record[1])
        print("Amount: Rs.", record[2])
        print("Category:", record[3])
        print("Type:", record[4])
        print("Date:", record[5])
else:
    print("No transactions found!")

# Close connection
connection.close()
