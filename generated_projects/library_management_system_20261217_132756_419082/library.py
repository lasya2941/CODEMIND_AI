import os
import json
from typing import Dict, List, Optional
from models import Book, Member


class Library:
    def __init__(self, storage_file: str = "library_data.json"):
        self.storage_file = storage_file
        self.books: Dict[str, Book] = {}
        self.members: Dict[str, Member] = {}
        self.load_data()

    def add_book(self, isbn: str, title: str, author: str, total_copies: int = 1) -> Book:
        if isbn in self.books:
            raise ValueError(f"Book with ISBN {isbn} already exists.")
        book = Book(isbn, title, author, total_copies)
        self.books[isbn] = book
        self.save_data()
        return book

    def find_book(self, isbn: str) -> Optional[Book]:
        return self.books.get(isbn)

    def add_member(self, member_id: str, name: str, email: str) -> Member:
        if member_id in self.members:
            raise ValueError(f"Member with ID {member_id} already exists.")
        member = Member(member_id, name, email)
        self.members[member_id] = member
        self.save_data()
        return member

    def find_member(self, member_id: str) -> Optional[Member]:
        return self.members.get(member_id)

    def borrow_book(self, member_id: str, isbn: str) -> bool:
        member = self.find_member(member_id)
        if not member:
            raise ValueError(f"Member {member_id} not found.")
        
        book = self.find_book(isbn)
        if not book:
            raise ValueError(f"Book {isbn} not found.")
            
        if book.available_copies <= 0:
            raise ValueError(f"Book '{book.title}' has no available copies.")
            
        if isbn in member.borrowed_books:
            raise ValueError(f"Member has already borrowed book {isbn}.")

        book.available_copies -= 1
        member.borrowed_books.append(isbn)
        self.save_data()
        return True

    def return_book(self, member_id: str, isbn: str) -> bool:
        member = self.find_member(member_id)
        if not member:
            raise ValueError(f"Member {member_id} not found.")
        
        book = self.find_book(isbn)
        if not book:
            raise ValueError(f"Book {isbn} not found.")
            
        if isbn not in member.borrowed_books:
            raise ValueError(f"Member did not borrow book {isbn}.")

        book.available_copies += 1
        member.borrowed_books.remove(isbn)
        self.save_data()
        return True

    def save_data(self) -> None:
        data = {
            "books": [book.to_dict() for book in self.books.values()],
            "members": [member.to_dict() for member in self.members.values()]
        }
        try:
            with open(self.storage_file, "w") as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            print(f"Error saving data: {e}")

    def load_data(self) -> None:
        if not os.path.exists(self.storage_file):
            return
        try:
            with open(self.storage_file, "r") as f:
                data = json.load(f)
                self.books = {b["isbn"]: Book.from_dict(b) for b in data.get("books", [])}
                self.members = {m["member_id"]: Member.from_dict(m) for m in data.get("members", [])}
        except (IOError, json.JSONDecodeError) as e:
            print(f"Error loading data: {e}")
