# lab_3_expenses_tracker_application

Simple command-line Personal Finance Tracker (vanilla Python).

# lab_3_expenses_tracker_application

Simple command-line Personal Finance Tracker (vanilla Python).

Usage
-----

1. (Optional) Run the setup script to initialize files (PowerShell on Windows):

```powershell
.\setup.ps1
```

2. Run the tracker with Python 3. There are two tracker files in this repo:

- `expenses-tracker.py` (original — may contain accidental formatting)
- `expenses_tracker.py` (clean, working copy)

To run the clean, working copy:

```powershell
python .\expenses_tracker.py
```

Features implemented (Part 1):
- Main menu with options: Check Remaining Balance, View Expenses, Add New Expense, Exit.
- Balance stored in `balance.txt` (created automatically if missing).
- Expenses saved per day in files named `expenses_YYYY-MM-DD.txt`.
- Add expense flow validates date/amount, checks available balance, updates `balance.txt`.
- View expenses supports searching by item name or by amount.

Archive script
--------------

Use `archive_expenses.sh` (bash) to archive expense files into `archives/YYYY-MM-DD/` and to search archived files by date.

Examples:

```bash
./archive_expenses.sh archive expenses_2025-11-07.txt
./archive_expenses.sh search 2025-11-07
```
