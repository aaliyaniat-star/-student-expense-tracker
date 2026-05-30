import sqlite3

# Connect to database
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT
)
""")

conn.commit()
while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Spending")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Add Expense
    if choice == "1":
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        date = input("Enter date (YYYY-MM-DD): ")

        cursor.execute(
            "INSERT INTO expenses(amount, category, date) VALUES (?, ?, ?)",
            (amount, category, date)
        )

        conn.commit()
        print("Expense added successfully!")

    # View Expenses
    elif choice == "2":
        cursor.execute("SELECT * FROM expenses")

        expenses = cursor.fetchall()

        print("\nAll Expenses:")
        for expense in expenses:
            print(expense)

    # Delete Expense
    elif choice == "3":
        expense_id = int(input("Enter Expense ID to delete: "))

        cursor.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        conn.commit()

        print("Expense deleted successfully!")

    # Total Spending
    elif choice == "4":
        cursor.execute("SELECT SUM(amount) FROM expenses")

        total = cursor.fetchone()[0]

        if total is None:
            total = 0

        print(f"\nTotal Spending: ₹{total}")

    # Exit
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")

conn.close()