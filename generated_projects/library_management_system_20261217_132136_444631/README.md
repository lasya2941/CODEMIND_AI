# Library Management System

A robust, modular Python-based Library Management System that supports adding books, searching, issuing books to students, tracking transactions, and returning books with persistent JSON storage.

## Features

1. **Book Management**: Add new books with ID, title, author, and category with strict validation.
2. **Catalog Viewing**: View all available books in the system.
3. **Search Functionality**: Search books by ID, title, or author.
4. **Book Issuing**: Issue available books to students, recording student details and timestamps.
5. **Book Returns**: Return issued books and automatically update book availability and transaction status.
6. **Transaction Tracking**: Track all issued books and history with return statuses.
7. **Availability Guard**: Prevent issuing books that are already checked out or do not exist.
8. **Persistence**: Automatically save and load book and transaction records using JSON files.

## Project Structure

```
library_management_system/
│
├── models.py         # Data structures for Book and Transaction
├── storage.py        # Persistence layer for JSON data handling
├── library.py        # Core business logic for library operations
├── main.py           # Command-line interface / entry point
└── tests/
    └── test_library.py # Comprehensive pytest test suite
```

## Running Tests

Ensure `pytest` is installed, then run:

```bash
pytest
```

## Running the Application

```bash
python main.py
```
