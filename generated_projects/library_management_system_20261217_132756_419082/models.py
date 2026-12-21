from datetime import date
from typing import Dict, Any


class Book:
    def __init__(self, isbn: str, title: str, author: str, total_copies: int = 1):
        if not isbn or not title or not author:
            raise ValueError("ISBN, title, and author cannot be empty.")
        if total_copies < 0:
            raise ValueError("Total copies cannot be negative.")
        
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def to_dict(self) -> Dict[str, Any]:
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "available_copies": self.available_copies
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Book':
        book = cls(
            isbn=data["isbn"],
            title=data["title"],
            author=data["author"],
            total_copies=data["total_copies"]
        )
        book.available_copies = data.get("available_copies", book.total_copies)
        return book


class Member:
    def __init__(self, member_id: str, name: str, email: str):
        if not member_id or not name or not email:
            raise ValueError("Member ID, name, and email cannot be empty.")
        
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed_books = []  # List of ISBNs

    To_dict = lambda self: {
        "member_id": self.member_id,
        "name": self.name,
        "email": self.email,
        "borrowed_books": self.borrowed_books
    }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
            "borrowed_books": self.borrowed_books
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Member':
        member = cls(
            member_id=data["member_id"],
            name=data["name"],
            email=data["email"]
        )
        member.borrowed_books = data.get("borrowed_books", [])
        return member
