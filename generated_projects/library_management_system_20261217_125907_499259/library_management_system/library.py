"""Core Library management logic."""

from typing import Dict, List, Optional
from library_management_system.models import Book, User
from library_management_system.storage import Storage
from library_management_system.exceptions import (
    BookNotFoundError,
    BookAlreadyExistsError,
    OutOfStockError,
    UserNotFoundError,
    UserAlreadyExistsError,
    InvalidOperationError,
)


class Library:
    """Manages books, users, issuing, and returning operations."""

    def __init__(self, storage: Optional[Storage] = None):
        self.storage = storage or Storage()
        self.books: Dict[str, Book] = {}
        self.users: Dict[str, User] = {}
        self.load()

    def save(self) -> None:
        """Persist current state."""
        self.storage.save_data(self.books, self.users)

    def load(self) -> None:
        """Load state from storage."""
        self.books, self.users = self.storage.load_data()

    def add_book(self, isbn: str, title: str, author: str, quantity: int) -> Book:
        isbn_clean = isbn.strip()
        if isbn_clean in self.books:
            raise BookAlreadyExistsError(f"Book with ISBN '{isbn_clean}' already exists.")
        
        book = Book(isbn=isbn_clean, title=title, author=author, total_quantity=quantity)
        self.books[isbn_clean] = book
        self.save()
        return book

    def register_user(self, user_id: str, name: str) -> User:
        uid_clean = user_id.strip()
        if uid_clean in self.users:
            raise UserAlreadyExistsError(f"User with ID '{uid_clean}' already exists.")

        user = User(user_id=uid_clean, name=name)
        self.users[uid_clean] = user
        self.save()
        return user

    def search_books(self, query: str) -> List[Book]:
        if not query or not isinstance(query, str):
            return []
        
        q = query.lower().strip()
        results = []
        for book in self.books.values():
            if (q in book.isbn.lower() or 
                q in book.title.lower() or 
                q in book.author.lower()):
                results.append(book)
        return results

    def issue_book(self, isbn: str, user_id: str) -> None:
        isbn_clean = isbn.strip()
        uid_clean = user_id.strip()

        if isbn_clean not in self.books:
            raise BookNotFoundError(f"Book with ISBN '{isbn_clean}' not found.")
        if uid_clean not in self.users:
            raise UserNotFoundError(f"User with ID '{uid_clean}' not found.")

        book = self.books[isbn_clean]
        user = self.users[uid_clean]

        if book.available_quantity <= 0:
            raise OutOfStockError(f"Book '{book.title}' is currently out of stock.")

        book.available_quantity -= 1
        user.borrowed_books.append(book.isbn)
        self.save()

    def return_book(self, isbn: str, user_id: str) -> None:
        isbn_clean = isbn.strip()
        uid_clean = user_id.strip()

        if isbn_clean not in self.books:
            raise BookNotFoundError(f"Book with ISBN '{isbn_clean}' not found.")
        if uid_clean not in self.users:
            raise UserNotFoundError(f"User with ID '{uid_clean}' not found.")

        book = self.books[isbn_clean]
        user = self.users[uid_clean]

        if isbn_clean not in user.borrowed_books:
            raise InvalidOperationError(f"User '{user.name}' did not borrow book '{book.title}'.")

        user.borrowed_books.remove(isbn_clean)
        book.available_quantity = min(book.total_quantity, book.available_quantity + 1)
        self.save()
