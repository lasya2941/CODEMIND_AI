"""Persistence layer for saving and loading library data."""

import json
import os
from typing import Dict, List, Any
from library_management_system.models import Book, User


class Storage:
    """Handles JSON file storage for books and users."""

    def __init__(self, filepath: str = "library_data.json"):
        self.filepath = filepath

    def save_data(self, books: Dict[str, Book], users: Dict[str, User]) -> None:
        data = {
            "books": [book.to_dict() for book in books.values()],
            "users": [user.to_dict() for user in users.values()],
        }
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            raise RuntimeError(f"Failed to save data to {self.filepath}: {e}")

    def load_data(self) -> tuple[Dict[str, Book], Dict[str, User]]:
        if not os.path.exists(self.filepath):
            return {}, {}

        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (IOError, json.JSONDecodeError) as e:
            raise RuntimeError(f"Failed to load data from {self.filepath}: {e}")

        books = {}
        for b_dict in data.get("books", []):
            book = Book.from_dict(b_dict)
            books[book.isbn] = book

        users = {}
        for u_dict in data.get("users", []):
            user = User.from_dict(u_dict)
            users[user.user_id] = user

        return books, users
