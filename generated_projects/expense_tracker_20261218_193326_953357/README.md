# Expense Tracker System

A complete Python application for managing and tracking personal expenses.

## Features
- Add expenses with amount, category, date, and description.
- View all recorded expenses.
- Search expenses by category.
- Calculate total expenses across all records.
- Calculate monthly expenses filtered by year and month (YYYY-MM).
- Display the highest recorded expense.
- Delete expenses by unique ID.
- Robust input validation and persistent JSON storage.
- Modular architecture with comprehensive unit tests.

## Project Structure
```text
expense_tracker/
├── __init__.py
├── models.py
├── storage.py
└── tracker.py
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
```bash
pytest
```
