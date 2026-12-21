import json
import os
from typing import List, Optional
from library.book import Book


class LibraryManager:
    """Manages the collection of books and library operations."""

    def __init__(self, storage_file: Optional[str] = None):
        self.books: dict[str, Book] = {}
        self.storage_file = storage_file
        if self.storage_file:
            self.load_data()

    def add_book(self, isbn: str, title: str, author: str, total_copies: int = 1) -> Book:
        """Add a new book or update copies if ISBN already exists."""
        isbn_clean = isbn.strip()
        if isbn_clean in self.books:
            book = self.books[isbn_clean]
            book.total_copies += total_copies
            book.available_copies += total_copies
        else:
            book = Book(isbn_clean, title, author, total_copies)
            self.books[isbn_clean] = book
        
        self.save_data()
        return book

    def search_books(self, query: str) -> List[Book]:
        """Search books by title, author, or ISBN (case-insensitive substring match)."""
        if not query or not isinstance(query, str):
            return []
        
        query_lower = query.strip().lower()
        results = []
        for book in self.books.values():
            if (
                query_lower in book.isbn.lower() or
                query_lower in book.title.lower() or
                query_lower in book.author.lower()
            ):
                results.append(book)
        return results

    def issue_book(self, isbn: str) -> bool:
        """Issue a book by ISBN."""
        isbn_clean = isbn.strip()
        if isbn_clean not in self.books:
            raise KeyError(f"Book with ISBN '{isbn_clean}' not found in library.")
        
        book = self.books[isbn_clean]
        success = book.issue_copy()
        if success:
            self.save_data()
        return success

    def return_book(self, isbn: str) -> bool:
        """Return a book by ISBN."""
        isbn_clean = isbn.strip()
        if isbn_clean not in self.books:
            raise KeyError(f"Book with ISBN '{isbn_clean}' not found in library.")
        
        book = self.books[isbn_clean]
        success = book.return_copy()
        if success:
            self.save_data()
        return success

    def get_all_books(self) -> List[Book]:
        """Return a list of all books in the library."""
        return list(self.books.values())

    def save_data(self) -> None:
        """Save books data to JSON storage file if specified."""
        if not self.storage_file:
            return
        try:
            data = [book.to_dict() for book in self.books.values()]
            with open(self.storage_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"Warning: Could not save data to {self.storage_file}: {e}")

    def load_data(self) -> None:
        """Load books data from JSON storage file if it exists."""
        if not self.storage_file or not os.path.exists(self.storage_file):
            return
        try:
            with open(self.storage_file, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.books = {}
                for item in data:
                    book = Book.from_dict(item)
                    self.books[book.isbn] = book
        except (IOError, json.JSONDecodeError) as e:
            print(f"Warning: Could not load data from {self.storage_file}: {e}")
            self.books = {}
