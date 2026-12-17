
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")

cursor = connection.cursor()

# Create expenses table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL,
    type TEXT NOT NULL,
    date TEXT NOT NULL
)
""")

# Save changes
connection.commit()

print("Expenses table created successfully!")

# Close connection
connection.close()

print("Database connection closed!")
