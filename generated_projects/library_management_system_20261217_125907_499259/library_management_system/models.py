"""Data models for Book and User."""

from typing import Dict, Any


class Book:
    """Represents a book in the library."""

    def __init__(self, isbn: str, title: str, author: str, total_quantity: int):
        if not isbn or not isinstance(isbn, str):
            raise ValueError("ISBN must be a non-empty string.")
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string.")
        if not author or not isinstance(author, str):
            raise ValueError("Author must be a non-empty string.")
        if not isinstance(total_quantity, int) or total_quantity < 0:
            raise ValueError("Total quantity must be a non-negative integer.")

        self.isbn = isbn.strip()
        self.title = title.strip()
        self.author = author.strip()
        self.total_quantity = total_quantity
        self.available_quantity = total_quantity

    def to_dict(self) -> Dict[str, Any]:
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "total_quantity": self.total_quantity,
            "available_quantity": self.available_quantity,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Book":
        book = cls(
            isbn=data["isbn"],
            title=data["title"],
            author=data["author"],
            total_quantity=data["total_quantity"],
        )
        book.available_quantity = data.get("available_quantity", book.total_quantity)
        return book


class User:
    """Represents a library member."""

    def __init__(self, user_id: str, name: str):
        if not user_id or not isinstance(user_id, str):
            raise ValueError("User ID must be a non-empty string.")
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a non-empty string.")

        self.user_id = user_id.strip()
        self.name = name.strip()
        self.borrowed_books: list = []  # List of ISBNs

    def to_dict(self) -> Dict[str, Any]:
        return {
            "user_id": self.user_id,
            "name": self.name,
            "borrowed_books": list(self.borrowed_books),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        user = cls(
            user_id=data["user_id"],
            name=data["name"],
        )
        user.borrowed_books = list(data.get("borrowed_books", []))
        return user
