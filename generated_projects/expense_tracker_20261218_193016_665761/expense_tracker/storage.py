import json
import os
from typing import List
from expense_tracker.models import Expense

class Storage:
    def __init__(self, filepath: str = "expenses.json"):
        self.filepath = filepath

    def load_expenses(self) -> List[Expense]:
        if not os.path.exists(self.filepath):
            return []
        try:
            with open(self.filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Expense.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            return []

    def save_expenses(self, expenses: List[Expense]) -> None:
        try:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                data = [e.to_dict() for e in expenses]
                json.dump(data, f, indent=4)
        except IOError as e:
            raise IOError(f"Failed to save expenses to file: {e}")
