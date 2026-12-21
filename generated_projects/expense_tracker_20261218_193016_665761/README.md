# Expense Tracker System

A complete modular Expense Tracker System built in Python with persistent JSON storage, comprehensive input validations, analytics, and pytest test suite.

## Features

1. Add a new expense with amount, category, date (YYYY-MM-DD), and description.
2. View all recorded expenses.
3. Search expenses by category.
4. Calculate total expenses across all records.
5. Calculate total expenses for a specific month (YYYY-MM).
6. Display the highest expense record.
7. Delete an expense by its unique ID.
8. Robust input validation and error handling.
9. Persistent storage using JSON files.
10. Modular code architecture organized into clean packages and modules.

## Project Structure

```text
expense_tracker/
├── __init__.py
├── models.py
├── storage.py
├── tracker.py
main.py
tests/
└── test_main.py
README.md
```

## Running the Application

```bash
python main.py
```

## Running Tests

Ensure you have `pytest` installed, then run:

```bash
pytest
```
