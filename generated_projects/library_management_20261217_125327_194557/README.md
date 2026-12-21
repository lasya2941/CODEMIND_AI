# Library Management System

A complete, modular, and robust Python Library Management System that supports adding books, searching books, issuing books, and returning books with input validation and persistence.

## Features

1. **Add Books**: Add new books with ISBN, title, author, and number of copies. Adding an existing ISBN automatically increases the copy count.
2. **Search Books**: Search the library collection dynamically by ISBN, title, or author (case-insensitive).
3. **Issue Books**: Check out available copies of books by ISBN.
4. **Return Books**: Return borrowed copies back to the library inventory.
5. **Data Persistence**: Automatically saves and loads library data from a JSON file (`library_data.json`).
6. **Input Validation & Error Handling**: Robust error handling for missing books, invalid quantities, and malformed inputs.

## Project Structure

```text
library_management/
│
├── library/
│   ├── __init__.py
│   ├── book.py         # Book model and core logic
│   └── manager.py      # Library collection management and persistence
│
├── tests/
│   └── test_main.py    # Comprehensive unit tests
│
├── main.py             # CLI application entry point
└── README.md           # Documentation
```

## Running the Application

To run the interactive command-line interface:

```bash
python main.py
```

## Running Tests

To run the unit test suite:

```bash
python -m unittest discover tests
```
