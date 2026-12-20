import csv
import os

FILE_NAME = "expenses.csv"


def create_file():
    """Create the CSV file with a header if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow(["Description", "Amount"])


def add_expense():
    """Add an expense to the CSV file."""
    description = input("Enter expense description: ").strip()
    if not description:
        print("Description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount (Rs.): "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
            csv.writer(file).writerow([description, amount])
        print("Expense added successfully!")
    except ValueError:
        print("Please enter a valid numeric amount.")


def view_expenses():
    """Display all saved expenses."""
    print("\n----- ALL EXPENSES -----")
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        found = False
        for row in reader:
            if len(row) >= 2:
                print("Description: {} | Amount: Rs. {}".format(row[0], row[1]))
                found = True
        if not found:
            print("No expenses found.")


def total_expenses():
    """Calculate and display the total amount spent."""
    total = 0.0
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            if len(row) >= 2:
                try:
                    total += float(row[1])
                except ValueError:
                    continue
    print("\nTotal Expenses: Rs. {:.2f}".format(total))


def main():
    create_file()
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Expenses")
        print("4. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
