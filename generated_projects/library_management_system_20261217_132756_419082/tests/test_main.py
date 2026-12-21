import os
import pytest
from models import Book, Member
from library import Library


@pytest.fixture
def temp_library(tmp_path):
    test_file = tmp_path / "test_library.json"
    return Library(storage_file=str(test_file))


def test_book_creation():
    book = Book("123", "Python 101", "Jane Doe", 3)
    assert book.isbn == "123"
    assert book.title == "Python 101"
    assert book.author == "Jane Doe"
    assert book.total_copies == 3
    assert book.available_copies == 3

    with pytest.raises(ValueError):
        Book("", "Title", "Author")

    with pytest.raises(ValueError):
        Book("123", "Title", "Author", -1)


def test_member_creation():
    member = Member("M1", "John Smith", "john@example.com")
    assert member.member_id == "M1"
    assert member.name == "John Smith"
    assert member.email == "john@example.com"
    assert member.borrowed_books == []

    with pytest.raises(ValueError):
        Member("", "Name", "Email")


def test_add_book(temp_library):
    book = temp_library.add_book("12345", "Test Book", "Author A", 2)
    assert temp_library.find_book("12345") == book

    with pytest.raises(ValueError):
        temp_library.add_book("12345", "Duplicate", "Author B")


def test_add_member(temp_library):
    member = temp_library.add_member("M001", "Alice", "alice@example.com")
    assert temp_library.find_member("M001") == member

    with pytest.raises(ValueError):
        temp_library.add_member("M001", "Bob", "bob@example.com")


def test_borrow_and_return_book(temp_library):
    temp_library.add_book("B1", "Learning Python", "Mark", 1)
    temp_library.add_member("M1", "Charlie", "charlie@example.com")

    # Borrow book successfully
    assert temp_library.borrow_book("M1", "B1") is True
    book = temp_library.find_book("B1")
    member = temp_library.find_member("M1")
    assert book.available_copies == 0
    assert "B1" in member.borrowed_books

    # Try to borrow when 0 copies available
    with pytest.raises(ValueError):
        temp_library.add_member("M2", "David", "david@example.com")
        temp_library.borrow_book("M2", "B1")

    # Return book successfully
    assert temp_library.return_book("M1", "B1") is True
    assert book.available_copies == 1
    assert "B1" not in member.borrowed_books

    # Try to return book not borrowed
    with pytest.raises(ValueError):
        temp_library.return_book("M1", "B1")
