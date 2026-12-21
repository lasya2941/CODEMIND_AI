# Library Management System

A robust, object-oriented Python library management system featuring book management, user management, searching, issuing, and returning books with comprehensive input validation and exception handling.

## Features

- **Book Management**: Add new books with unique ISBNs, title, author, and quantity tracking.
- **User Management**: Register library members.
- **Search**: Search books by title, author, or ISBN.
- **Issue Books**: Issue available books to registered members, decrementing stock.
- **Return Books**: Return issued books back to the library inventory.
- **Persistence**: Save and load library state automatically using JSON storage.

## Running Tests

To run the test suite using `pytest`:

```bash
pytest
```

## Usage Example

```python
from library_management_system.library import Library

lib = Library()
lib.add_book("978-0132350884", "Clean Code", "Robert C. Martin", 3)
lib.register_user("U001", "Alice Smith")
lib.issue_book("978-0132350884", "U001")
lib.return_book("978-0132350884", "U001")
```
