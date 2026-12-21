from datetime import datetime
from typing import List, Optional
from expense_tracker.models import Expense
from expense_tracker.storage import Storage

class ExpenseTracker:
    def __init__(self, storage: Optional[Storage] = None):
        self.storage = storage or Storage()
        self.expenses: List[Expense] = self.storage.load_expenses()

    def _generate_id(self) -> int:
        if not self.expenses:
            return 1
        return max(exp.id for exp in self.expenses) + 1

    def add_expense(self, amount: float, category: str, date: str, description: str) -> Expense:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

        if not category.strip():
            raise ValueError("Category cannot be empty.")

        new_id = self._generate_id()
        expense = Expense(new_id, float(amount), category.strip(), date, description.strip())
        self.expenses.append(expense)
        self.storage.save_expenses(self.expenses)
        return expense

    def get_all_expenses(self) -> List[Expense]:
        return self.expenses

    def search_by_category(self, category: str) -> List[Expense]:
        category = category.lower().strip()
        return [exp for exp in self.expenses if exp.category.lower() == category]

    def calculate_total(self) -> float:
        return sum(exp.amount for exp in self.expenses)

    def calculate_monthly(self, year_month: str) -> float:
        try:
            datetime.strptime(year_month, "%Y-%m")
        except ValueError:
            raise ValueError("Month must be in YYYY-MM format.")
        
        total = 0.0
        for exp in self.expenses:
            if exp.date.startswith(year_month):
                total += exp.amount
        return total

    def get_highest_expense(self) -> Optional[Expense]:
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda exp: exp.amount)

    def delete_expense(self, expense_id: int) -> bool:
        initial_length = len(self.expenses)
        self.expenses = [exp for exp in self.expenses if exp.id != expense_id]
        if len(self.expenses) < initial_length:
            self.storage.save_expenses(self.expenses)
            return True
        return False
