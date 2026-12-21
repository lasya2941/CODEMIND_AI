# Library Management System

A robust, object-oriented Library Management System built in Python. It supports managing books, members, borrowing/returning operations, and persistent JSON storage.

## Features
- **Book Management**: Add, search, and track inventory of books.
- **Member Management**: Register and manage library members.
- **Circulation**: Borrow and return books with validation against active loans and inventory limits.
- **Persistence**: Automatically saves and loads data using JSON storage.
- **Robust Error Handling**: Handles edge cases such as missing books, inactive members, and duplicate ISBNs.

## Running Tests
Install pytest and run:
```bash
pytest
```

## Running the Application
```bash
python main.py
```
