
import sqlite3
import os

# Get database location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_PATH = os.path.join(BASE_DIR, "expenses.db")


# Database connection function
def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    return connection


# Create expenses table
def create_table():

    connection = get_connection()
    cursor = connection.cursor()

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

    connection.commit()
    connection.close()

    print("Expense database created successfully!")


# Run program
if __name__ == "__main__":

    create_table()
