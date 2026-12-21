from datetime import datetime
from typing import List, Optional
from expense_tracker.models import Expense
from expense_tracker.storage import Storage

class ExpenseTracker:
    def __init__(self, storage: Storage):
        self.storage = storage
        self.expenses: List[Expense] = self.storage.load_expenses()

    def _get_next_id(self) -> int:
        if not self.expenses:
            return 1
        return max(e.id for e in self.expenses) + 1

    def add_expense(self, amount: float, category: str, date: str, description: str) -> Expense:
        try:
            amount_val = float(amount)
        except (TypeError, ValueError):
            raise ValueError("Amount must be a valid number.")

        if amount_val <= 0:
            raise ValueError("Amount must be greater than zero.")

        if not category or not category.strip():
            raise ValueError("Category cannot be empty.")

        if not date or not date.strip():
            raise ValueError("Date cannot be empty.")

        # Validate date format YYYY-MM-DD
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

        new_id = self._get_next_id()
        expense = Expense(
            id=new_id,
            amount=amount_val,
            category=category.strip(),
            date=date.strip(),
            description=description.strip() if description else ""
        )

        self.expenses.append(expense)
        self.storage.save_expenses(self.expenses)
        return expense

    def get_all_expenses(self) -> List[Expense]:
        return self.expenses

    def search_by_category(self, category: str) -> List[Expense]:
        if not category:
            return []
        query = category.strip().lower()
        return [e for e in self.expenses if e.category.lower() == query]

    def calculate_total(self) -> float:
        return sum(e.amount for e in self.expenses)

    def calculate_monthly(self, year_month: str) -> float:
        # year_month format: YYYY-MM
        if not year_month:
            return 0.0
        total = 0.0
        for e in self.expenses:
            if e.date.startswith(year_month):
                total += e.amount
        return total

    def get_highest_expense(self) -> Optional[Expense]:
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda e: e.amount)

    def delete_expense(self, expense_id: int) -> bool:
        initial_len = len(self.expenses)
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        if len(self.expenses) < initial_len:
            self.storage.save_expenses(self.expenses)
            return True
        return False
