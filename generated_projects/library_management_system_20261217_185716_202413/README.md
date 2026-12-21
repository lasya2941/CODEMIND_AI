# Python Library Management System

A robust, console-based Library Management System built in Python with persistent JSON storage, comprehensive input validation, and proper exception handling.

## Features

1. **Add Books**: Add books with unique Book ID, title, author, and quantity.
2. **Display Books**: View all available books in a neatly formatted table.
3. **Search Books**: Search books by exact Book ID or partial/full title match.
4. **Issue Books**: Issue available books to students while preventing issuance of out-of-stock items.
5. **Return Books**: Return previously issued books to restore available quantities.
6. **Update Books**: Modify book title, author, or total quantity with safety checks.
7. **Delete Books**: Remove books from the library (with checks preventing deletion of currently issued books).
8. **Persistent Storage**: Automatically saves and loads records from a JSON file (`library_data.json`).
9. **Validation & Exception Handling**: Robust checks against negative numbers, duplicate IDs, missing entries, and invalid menu choices.

## Project Structure

```text
library_management_system/
│
├── library.py          # Core business logic and data management
├── main.py             # Interactive CLI interface and user interaction
├── library_data.json   # Auto-generated persistent storage file
└── tests/
    └── test_main.py    # Unit tests using pytest
```

## Installation & Running

1. Ensure you have Python 3.7+ installed.
2. Clone or download the repository.
3. Run the application:
   ```bash
   python main.py
   ```

## Running Tests

To run the test suite using `pytest`:

```bash
pytest
```
