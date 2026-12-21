from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Transaction:
    id: Optional[int]
    type: str  # 'Income' or 'Expense'
    amount: float
    category: str
    date: str
    description: str

    def validate(self) -> None:
        if self.type not in ("Income", "Expense"):
            raise ValueError("Transaction type must be 'Income' or 'Expense'.")
        
        try:
            amt = float(self.amount)
            if amt <= 0:
                raise ValueError("Amount must be greater than zero.")
        except (TypeError, ValueError):
            raise ValueError("Invalid amount provided.")
            
        if not self.category or not self.category.strip():
            raise ValueError("Category cannot be empty.")
            
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")
