import json
import os
from typing import Dict, List
from models import Book, Transaction

class Storage:
    def __init__(self, books_file: str = "books.json", transactions_file: str = "transactions.json"):
        self.books_file = books_file
        self.transactions_file = transactions_file

    def load_books(self) -> Dict[str, Book]:
        if not os.path.exists(self.books_file):
            return {}
        try:
            with open(self.books_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return {b_id: Book.from_dict(b_data) for b_id, b_data in data.items()}
        except (json.JSONDecodeError, IOError):
            return {}

    def save_books(self, books: Dict[str, Book]) -> None:
        data = {b_id: book.to_dict() for b_id, book in books.items()}
        with open(self.books_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)

    def load_transactions(self) -> Dict[str, Transaction]:
        if not os.path.exists(self.transactions_file):
            return {}
        try:
            with open(self.transactions_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return {t_id: Transaction.from_dict(t_data) for t_id, t_data in data.items()}
        except (json.JSONDecodeError, IOError):
            return {}

    def save_transactions(self, transactions: Dict[str, Transaction]) -> None:
        data = {t_id: tx.to_dict() for t_id, tx in transactions.items()}
        with open(self.transactions_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
