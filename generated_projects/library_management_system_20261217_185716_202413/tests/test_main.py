import os
import pytest
from library import Library, Book


@pytest.fixture
def temp_library(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    file_path = d / "test_library.json"
    return Library(storage_file=str(file_path))


def test_add_book_success(temp_library):
    temp_library.add_book("B001", "Python Programming", "John Doe", 5)
    assert "B001" in temp_library.books
    book = temp_library.books["B001"]
    assert book.title == "Python Programming"
    assert book.author == "John Doe"
    assert book.quantity == 5
    assert book.available_quantity == 5


def test_add_duplicate_book_id(temp_library):
    temp_library.add_book(
        "B001", "Python Programming", "John Doe", 5
    )
    with pytest.raises(ValueError):
        temp_library.add_book("B001", "Advanced Python", "Jane Doe", 3)


def test_add_negative_quantity(temp_library):
    with pytest.raises(ValueError):
        temp_library.add_book(
            "B002", "Bad Quantity", "Someone", -2
        )


def test_search_books(temp_library):
    temp_library.add_book("B001", "Data Structures", "Alice", 3)
    temp_library.add_book("B002", "Database Systems", "Bob", 2)

    # Search by ID
    res_id = temp_library.search_books("B001")
    assert len(res_id) == 1
    assert res_id[0].title == "Data Structures"

    # Search by title substring
    res_title = temp_library.search_books("database")
    assert len(res_title) == 1
    assert res_title[0].book_id == "B002"

    # Search non-existent
    res_none = temp_library.search_books("NonExistent")
    assert len(res_none) == 0


def test_issue_and_return_book(temp_library):
    temp_library.add_book("B001", "Algorithms", "Charlie", 1)
    
    # Issue book
    temp_library.issue_book("B001", "Student A")
    assert temp_library.books["B001"].available_quantity == 0
    assert temp_library.books["B001"].issued_count == 1

    # Issue unavailable book
    with pytest.raises(ValueError):
        temp_library.issue_book("B001", "Student B")

    # Return book
    temp_library.return_book("B001")
    assert temp_library.books["B001"].available_quantity == 1
    assert temp_library.books["B001"].issued_count == 0

    # Return when none issued
    with pytest.raises(ValueError):
        temp_library.return_book("B001")


def test_update_book(temp_library):
    temp_library.add_book("B001", "Old Title", "Old Author", 5)
    temp_library.issue_book("B001", "Student X")

    # Valid update
    temp_library.update_book("B001", title="New Title", quantity=10)
    book = temp_library.books[
        "B001"
    ]
    assert book.title == "New Title"
    assert book.author == "Old Author"
    assert book.quantity == 10
    assert book.available_quantity == 9

    # Invalid quantity less than issued count
    with pytest.raises(ValueError):
        temp_library.update_book("B001", quantity=0)


def test_delete_book(temp_library):
    temp_library.add_book("B001", "To Be Deleted", "Author", 2)
    temp_library.issue_book("B001", "Student")

    # Cannot delete issued book
    with pytest.raises(ValueError):
        temp_library.delete_book("B001")

    temp_library.return_book("B001")
    
    # Delete successfully
    temp_library.delete_book("B001")
    assert "B001" not in temp_library.books


def test_persistence(tmp_path):
    file_path = tmp_path / "persist.json"
    lib1 = Library(storage_file=str(file_path))
    lib1.add_book("P01", "Persistent Book", "Author P", 4)

    # Initialize new library instance with same file
    lib2 = Library(storage_file=str(file_path))
    assert "P01" in lib2.books
    assert lib2.books["P01"].title == "Persistent Book"
