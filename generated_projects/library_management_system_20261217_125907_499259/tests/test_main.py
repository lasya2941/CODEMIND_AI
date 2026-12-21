"""Pytest tests for Library Management System."""

import os
import pytest
from library_management_system.library import Library
from library_management_system.storage import Storage
from library_management_system.exceptions import (
    BookNotFoundError,
    BookAlreadyExistsError,
    OutOfStockError,
    UserNotFoundError,
    UserAlreadyExistsError,
    InvalidOperationError,
)


@pytest.fixture
def temp_storage(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    file_path = d / "test_library.json"
    return Storage(filepath=str(file_path))


@pytest.fixture
def library(temp_storage):
    return Library(storage=temp_storage)


def test_add_and_search_book(library):
    library.add_book("123", "Python Programming", "Guido", 2)
    results = library.search_books("python")
    assert len(results) == 1
    assert results[0].title == "Python Programming"

    # Test duplicate book addition
    with pytest.raises(BookAlreadyExistsError):
        library.add_book("123", "Duplicate", "Someone", 1)


def test_register_user(library):
    user = library.register_user("U1", "Alice")
    assert user.name == "Alice"
    assert user.user_id == "U1"

    # Test duplicate user registration
    with pytest.raises(UserAlreadyExistsError):
        library.register_user("U1", "Bob")


def test_issue_and_return_book(library):
    library.add_book("978-1", "Test Book", "Author X", 1)
    library.register_user("U100", "Bob")

    # Issue book
    library.issue_book("978-1", "U100")
    book = library.books["978-1"]
    assert book.available_quantity == 0
    user = library.users["U100"]
    assert "978-1" in user.borrowed_books

    # Issue when out of stock
    library.register_user("U101", "Charlie")
    with pytest.raises(OutOfStockError):
        library.issue_book("978-1", "U101")

    # Return book
    library.return_book("978-1", "U100")
    assert book.available_quantity == 1
    assert "978-1" not in user.borrowed_books


def test_invalid_issue_and_return(library):
    # Non-existent book
    with pytest.raises(BookNotFoundError):
        library.issue_book("999", "U1")

    library.register_user("U1", "Alice")
    library.add_book("111", "Book", "Author", 1)

    # Non-existent user
    with pytest.raises(UserNotFoundError):
        library.issue_book("111", "U999")

    # Return unborrowed book
    with pytest.raises(InvalidOperationError):
        library.return_book("111", "U1")


def test_invalid_models():
    from library_management_system.models import Book, User
    with pytest.raises(ValueError):
        Book("", "Title", "Author", 1)
    with pytest.raises(ValueError):
        Book("123", "", "Author", 1)
    with pytest.raises(ValueError):
        Book("123", "Title", "", 1)
    with pytest.raises(ValueError):
        Book("123", "Title", "Author", -1)

    with pytest.raises(ValueError):
        User("", "Name")
    with pytest.raises(ValueError):
        User("U1", "")
