from datetime import datetime
from typing import Dict, List, Optional
from models import Book, Transaction
from storage import Storage

class LibraryException(Exception):
    pass

class BookNotFoundError(LibraryException):
    pass

class BookAlreadyExistsError(LibraryException):
    pass

class BookNotAvailableError(LibraryException):
    pass

class TransactionNotFoundError(LibraryException):
    pass

class Library:
    def __init__(self, storage: Optional[Storage] = None):
        self.storage = storage or Storage()
        self.books: Dict[str, Book] = self.storage.load_books()
        self.transactions: Dict[str, Transaction] = self.storage.load_transactions()

    def _persist(self) -> None:
        self.storage.save_books(self.books)
        self.storage.save_transactions(self.transactions)

    def add_book(self, book_id: str, title: str, author: str, category: str) -> Book:
        book_id = book_id.strip()
        title = title.strip()
        author = author.strip()
        category = category.strip()

        if not book_id or not title or not author or not category:
            raise ValueError("All book fields must be non-empty strings.")

        if book_id in self.books:
            raise BookAlreadyExistsError(f"Book with ID '{book_id}' already exists.")

        book = Book(book_id=book_id, title=title, author=author, category=category, is_available=True)
        self.books[book_id] = book
        self._persist()
        return book

    def view_available_books(self) -> List[Book]:
        return [book for book in self.books.values() if book.is_available]

    def view_all_books(self) -> List[Book]:
        return list(self.books.values())

    def search_books(self, query: str) -> List[Book]:
        query = query.strip().lower()
        if not query:
            return []
        
        results = []
        for book in self.books.values():
            if (
                query in book.book_id.lower() or
                query in book.title.lower() or
                query in book.author.lower() or
                query in book.category.lower()
            ):
                results.append(book)
        return results

    def issue_book(self, book_id: str, student_name: str, student_id: str) -> Transaction:
        book_id = book_id.strip()
        student_name = student_name.strip()
        student_id = student_id.strip()

        if not book_id or not student_name or not student_id:
            raise ValueError("Book ID, student name, and student ID must not be empty.")

        if book_id not in self.books:
            raise BookNotFoundError(f"Book with ID '{book_id}' does not exist.")

        book = self.books[book_id]
        if not book.is_available:
            raise BookNotAvailableError(f"Book '{book.title}' (ID: {book_id}) is currently unavailable.")

        book.is_available = False
        
        tx_id = f"TX-{datetime.now().strftime('%Y%m%d%H%M%S')}-{book_id}"
        issue_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        transaction = Transaction(
            transaction_id=tx_id,
            book_id=book_id,
            student_name=student_name,
            student_id=student_id,
            issue_date=issue_date,
            status="ISSUED"
        )

        self.transactions[tx_id] = transaction
        self._persist()
        return transaction

    def return_book(self, transaction_id: str) -> Transaction:
        transaction_id = transaction_id.strip()
        if not transaction_id:
            raise ValueError("Transaction ID must not be empty.")

        if transaction_id not in self.transactions:
            raise TransactionNotFoundError(f"Transaction with ID '{transaction_id}' does not exist.")

        tx = self.transactions[transaction_id]
        if tx.status == "RETURNED":
            raise LibraryException(f"Transaction '{transaction_id}' has already been returned.")

        if tx.book_id in self.books:
            self.books[tx.book_id].is_available = True

        tx.status = "RETURNED"
        tx.return_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        self._persist()
        return tx

    def get_all_transactions(self) -> List[Transaction]:
        return list(self.transactions.values())

    def get_active_transactions(self) -> List[Transaction]:
        return [tx for tx in self.transactions.values() if tx.status == "ISSUED"]
