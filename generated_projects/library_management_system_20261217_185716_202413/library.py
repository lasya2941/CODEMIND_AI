import json
import os
from typing import Dict, List, Optional


class Book:
    """Represents an individual book in the library."""

    def __init__(self, book_id: str, title: str, author: str, quantity: int, issued_count: int = 0):
        self.book_id = book_id.strip()
        self.title = title.strip()
        self.author = author.strip()
        self.quantity = int(quantity)
        self.issued_count = int(issued_count)

    @property
    def available_quantity(self) -> int:
        return self.quantity - self.issued_count

    def to_dict(self) -> dict:
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "quantity": self.quantity,
            "issued_count": self.issued_count,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Book':
        return cls(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            quantity=data["quantity"],
            issued_count=data.get("issued_count", 0),
        )


class Library:
    """Manages a collection of books and their issuance."""

    def __init__(self, storage_file: str = "library_data.json"):
        self.storage_file = storage_file
        self.books: Dict[str, Book] = {}
        self.load_data()

    def load_data(self) -> None:
        """Loads book records from the JSON storage file."""
        if not os.path.exists(self.storage_file):
            self.books = {}
            return
        try:
            with open(self.storage_file, "r", encoding="utf-8") as f:
                content = f.read().strip()
                if not content:
                    self.books = {}
                    return
                data = json.loads(content)
                self.books = {b_id: Book.from_dict(b_data) for b_id, b_data in data.items()}
        except (json.JSONDecodeError, IOError) as e:
            print(f"[Error] Could not load data from {self.storage_file}: {e}")
            self.books = {}

    def save_data(self) -> None:
        """Saves book records to the JSON storage file."""
        try:
            data = {b_id: book.to_dict() for b_id, book in self.books.items()}
            with open(self.storage_file, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"[Error] Could not save data to {self.storage_file}: {e}")

    def add_book(self, book_id: str, title: str, author: str, quantity: int) -> bool:
        """Adds a new book. Prevents duplicate Book IDs."""
        book_id = book_id.strip()
        if not book_id:
            raise ValueError("Book ID cannot be empty.")
        if book_id in self.books:
            raise ValueError(f"Book with ID '{book_id}' already exists.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        self.books[book_id] = Book(book_id, title, author, quantity)
        self.save_data()
        return True

    def get_all_books(self) -> List[Book]:
        """Returns a list of all books in the library."""
        return list(self.books.values())

    def search_books(self, query: str) -> List[Book]:
        """Searches books by Book ID or title (case-insensitive substring match)."""
        query = query.strip().lower()
        results = []
        for book in self.books.values():
            if query == book.book_id.lower() or query in book.title.lower():
                results.append(book)
        return results

    def issue_book(self, book_id: str, student_name: str) -> bool:
        """Issues a book to a student if available."""
        book_id = book_id.strip()
        if book_id not in self.books:
            raise KeyError(f"Book with ID '{book_id}' not found.")

        book = self.books[book_id]
        if book.available_quantity <= 0:
            raise ValueError(f"Book '{book.title}' is currently unavailable (All copies issued).")

        book.issued_count += 1
        self.save_data()
        return True

    def return_book(self, book_id: str) -> bool:
        """Returns an issued book back to the library."""
        book_id = book_id.strip()
        if book_id not in self.books:
            raise KeyError(f"Book with ID '{book_id}' not found.")

        book = self.books[book_id]
        if book.issued_count <= 0:
            raise ValueError(f"Book '{book.title}' has no issued copies to return.")

        book.issued_count -= 1
        self.save_data()
        return True

    def update_book(self, book_id: str, title: Optional[str] = None, author: Optional[str] = None, quantity: Optional[int] = None) -> bool:
        """Updates book details and quantity."""
        book_id = book_id.strip()
        if book_id not in self.books:
            raise KeyError(f"Book with ID '{book_id}' not found.")

        book = self.books[book_id]
        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty.")
            book.title = title.strip()
        if author is not None:
            if not author.strip():
                raise ValueError("Author cannot be empty.")
            book.author = author.strip()
        if quantity is not None:
            if quantity < 0:
                raise ValueError("Quantity cannot be negative.")
            if quantity < book.issued_count:
                raise ValueError(f"New quantity ({quantity}) cannot be less than currently issued copies ({book.issued_count}).")
            book.quantity = quantity

        self.save_data()
        return True

    def delete_book(self, book_id: str) -> bool:
        """Deletes a book from the library."""
        book_id = book_id.strip()
        if book_id not in self.books:
            raise KeyError(f"Book with ID '{book_id}' not found.")

        book = self.books[book_id]
        if book.issued_count > 0:
            raise ValueError(f"Cannot delete book '{book.title}' because {book.issued_count} copy/copies are currently issued.")

        del self.books[book_id]
        self.save_data()
        return True
