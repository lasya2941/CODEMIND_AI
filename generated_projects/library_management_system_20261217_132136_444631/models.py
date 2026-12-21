from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class Book:
    book_id: str
    title: str
    author: str
    category: str
    is_available: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Book':
        return cls(
            book_id=str(data.get('book_id', '')),
            title=str(data.get('title', '')),
            author=str(data.get('author', '')),
            category=str(data.get('category', '')),
            is_available=bool(data.get('is_available', True))
        )

@dataclass
class Transaction:
    transaction_id: str
    book_id: str
    student_name: str
    student_id: str
    issue_date: str
    return_date: str = ""
    status: str = "ISSUED"  # 'ISSUED' or 'RETURNED'

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Transaction':
        return cls(
            transaction_id=str(data.get('transaction_id', '')),
            book_id=str(data.get('book_id', '')),
            student_name=str(data.get('student_name', '')),
            student_id=str(data.get('student_id', '')),
            issue_date=str(data.get('issue_date', '')),
            return_date=str(data.get('return_date', '')),
            status=str(data.get('status', 'ISSUED'))
        )
