class Expense:
    def __init__(self, id: int, amount: float, category: str, date: str, description: str):
        self.id = id
        self.amount = float(amount)
        self.category = category
        self.date = date
        self.description = description

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Expense':
        return cls(
            id=data["id"],
            amount=data["amount"],
            category=data["category"],
            date=data["date"],
            description=data["description"]
        )

    def __repr__(self) -> str:
        return f"Expense(id={self.id}, amount={self.amount}, category='{self.category}', date='{self.date}', description='{self.description}')"
