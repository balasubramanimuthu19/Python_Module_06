
import logging

# Configure logging
logging.basicConfig(
    filename="expense_tracker.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("===== EXPENSE TRACKER LOGGING =====")

# Application started
logging.info("Expense Tracker application started")
print("Application started!")

# Adding transaction
try:
    title = input("Enter transaction name: ")
    amount = float(input("Enter amount: "))

    if title == "" or amount <= 0:
        raise ValueError("Invalid transaction details")

    logging.info("Transaction added successfully")
    print("Transaction added successfully!")

except ValueError as error:
    logging.error("Transaction failed: %s", error)
    print("Error:", error)

# Application closed
logging.info("Expense Tracker application closed")

print("Application closed!")
