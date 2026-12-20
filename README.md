# Python Programming Internship – Task 2
## Expense Tracker (Command-Line Application)

A simple Python CLI application to add expenses, view saved expenses, and calculate the total amount spent. Expense records are stored in a CSV file.

## Features
- Add an expense with a description and amount.
- View all saved expenses.
- Calculate total expenses.
- Store records persistently in `expenses.csv`.
- Validate empty descriptions and invalid or non-positive amounts.

## Project Structure
```text
Expense_Tracker/
├── expense_tracker.py
├── expenses.csv
├── README.md
└── .gitignore
```

## Requirements
- Python 3.x
- No external packages required. The project uses Python's built-in `csv` and `os` modules.

## Run in VS Code
1. Extract the ZIP file.
2. Open the `Expense_Tracker` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Run:
   ```bash
   python expense_tracker.py
   ```
   If needed, use `python3 expense_tracker.py`.

## Menu
- `1` – Add Expense
- `2` – View All Expenses
- `3` – View Total Expenses
- `4` – Exit

## CSV Storage
The application creates `expenses.csv` automatically if it does not exist. The included file starts with the header:
```csv
Description,Amount
```

## Example
```text
===== EXPENSE TRACKER =====
1. Add Expense
2. View All Expenses
3. View Total Expenses
4. Exit

Enter your choice: 1
Enter expense description: Coffee
Enter amount (Rs.): 50
Expense added successfully!
```

## Concepts Used
- Python functions, loops, and conditional statements
- User input
- CSV file reading and writing
- File handling
- Exception handling

**Internship Task:** Python Programming Internship – Task 2
