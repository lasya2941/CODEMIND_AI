import os
import pytest
from library import (
    Library,
    BookAlreadyExistsError,
    BookNotFoundError,
    BookNotAvailableError,
    TransactionNotFoundError,
    LibraryException
)
from storage import Storage

@pytest.fixture
def temp_storage(tmp_path):
    books_file = tmp_path / "test_books.json"
    transactions_file = tmp_path / "test_transactions.json"
    return Storage(books_file=str(books_file), transactions_file=str(transactions_file))

@pytest.fixture
def library(temp_storage):
    return Library(storage=temp_storage)

def test_add_book_success(library):
    book = library.add_book("B001", "Python Programming", "Guido van Rossum", "Technology")
    assert book.book_id == "B001"
    assert book.title == "Python Programming"
    assert book.author == "Guido van Rossum"
    assert book.category == "Technology"
    assert book.is_available is True

    all_books = library.view_all_books()
    assert len(all_books) == 1

def test_add_duplicate_book_raises_error(library):
    library.add_book("B001", "Python Programming", "Guido van Rossum", "Technology")
    with pytest.raises(BookAlreadyExistsError):
        library.add_book("B001", "Duplicate Book", "Someone", "Fiction")

def test_add_book_empty_fields_raises_error(library):
    with pytest.raises(ValueError):
        library.add_book("", "Title", "Author", "Category")
    with pytest.raises(ValueError):
        library.add_book("B002", "   ", "Author", "Category")

def test_view_available_and_all_books(library):
    library.add_book("B001", "Book 1", "Author 1", "Cat 1")
    library.add_book("B002", "Book 2", "Author 2", "Cat 2")
    
    library.issue_book("B001", "Alice", "S123")

    all_books = library.view_all_books()
    available_books = library.view_available_books()

    assert len(all_books) == 2
    assert len(available_books) == 1
    assert available_books[0].book_id == "B002"

def test_search_books(library):
    library.add_book("B001", "Advanced Python", "Guido", "Tech")
    library.add_book("B002", "Learning Java", "James", "Tech")
    library.add_book("B003", "Data Structures", "Alice", "Science")

    results = library.search_books("python")
    assert len(results) == 1
    assert results[0].book_id == "B001"

    results_author = library.search_books("james")
    assert len(results_author) == 1
    assert results_author[0].book_id == "B002"

    results_cat = library.search_books("science")
    assert len(results_cat) == 1
    assert results_cat[0].book_id == "B003"

def test_issue_book_success(library):
    library.add_book("B001", "Python Programming", "Guido", "Tech")
    tx = library.issue_book("B001", "Bob Smith", "STU001")

    assert tx.book_id == "B001"
    assert tx.student_name == "Bob Smith"
    assert tx.student_id == "STU001"
    assert tx.status == "ISSUED"

    book = library.books["B001"]
    assert book.is_available is False

def test_issue_unavailable_book_raises_error(library):
    library.add_book(
"B001", "Python Programming", "Guido", "Tech")
    library.issue_book("B001", "Bob Smith", "STU001")

    with pytest.raises(BookNotAvailableError):
        library.issue_book("B001", "Charlie Brown", "STU002")

def test_issue_nonexistent_book_raises_error(library):
    with pytest.raises(BookNotFoundError):
        library.issue_book("B999", "Bob Smith", "STU001")

def test_return_book_success(library):
    library.add_book("B001", "Python Programming", "Guido", "Tech")
    tx = library.issue_book("B001", "Bob Smith", "STU001")

    returned_tx = library.return_book(tx.transaction_id)
    assert returned_tx.status == "RETURNED"
    assert returned_tx.return_date != ""

    book = library.books["B001"]
    assert book.is_available is True

def test_return_invalid_transaction_raises_error(library):
    with pytest.raises(TransactionNotFoundError):
        library.return_book("INVALID-TX")

def test_return_already_returned_book_raises_error(library):
    library.add_book("B001", "Python Programming", "Guido", "Tech")
    tx = library.issue_book("B001", "Bob Smith", "STU001")
    library.return_book(tx.transaction_id)

    with pytest.raises(LibraryException):
        library.return_book(tx.transaction_id)

def test_persistence(temp_storage):
    lib1 = Library(storage=temp_storage)
    lib1.add_book("B001", "Persistent Book", "Author", "Category")
    lib1.issue_book("B001", "Student X", "S999")

    lib2 = Library(storage=temp_storage)
    assert "B001" in lib2.books
    assert lib2.books["B001"].title == "Persistent Book"
    assert lib2.books["B001"].is_available is False
    assert len(lib2.get_active_transactions()) == 1
