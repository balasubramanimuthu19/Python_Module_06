
import sqlite3
import unittest


class TestExpenseTracker(unittest.TestCase):

    def setUp(self):
        # Create temporary database
        self.connection = sqlite3.connect(":memory:")
        self.cursor = self.connection.cursor()

        # Create expenses table
        self.cursor.execute("""
            CREATE TABLE expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                amount REAL,
                category TEXT,
                type TEXT,
                date TEXT
            )
        """)

    def test_add_expense(self):
        self.cursor.execute("""
            INSERT INTO expenses
            (title, amount, category, type, date)
            VALUES (?, ?, ?, ?, ?)
        """, ("Lunch", 150, "Food", "Expense", "2026-12-17"))

        self.connection.commit()

        self.cursor.execute("SELECT * FROM expenses")
        record = self.cursor.fetchone()

        self.assertEqual(record[1], "Lunch")
        self.assertEqual(record[2], 150)

    def test_view_expense(self):
        self.cursor.execute("""
            INSERT INTO expenses
            (title, amount, category, type, date)
            VALUES (?, ?, ?, ?, ?)
        """, ("Bus", 50, "Travel", "Expense", "2026-12-17"))

        self.cursor.execute("SELECT * FROM expenses")
        records = self.cursor.fetchall()

        self.assertEqual(len(records), 1)

    def test_delete_expense(self):
        self.cursor.execute("""
            INSERT INTO expenses
            (title, amount, category, type, date)
            VALUES (?, ?, ?, ?, ?)
        """, ("Movie", 200, "Entertainment", "Expense", "2026-12-17"))

        self.cursor.execute(
            "DELETE FROM expenses WHERE title = ?",
            ("Movie",)
        )

        self.connection.commit()

        self.cursor.execute("SELECT * FROM expenses")
        records = self.cursor.fetchall()

        self.assertEqual(len(records), 0)

    def tearDown(self):
        self.connection.close()


if __name__ == "__main__":
    unittest.main()
