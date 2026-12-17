
import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("expenses.db")

print("Database connected successfully!")

# Create cursor
cursor = connection.cursor()

print("Cursor created successfully!")

# Close connection
connection.close()

print("Database connection closed!")
