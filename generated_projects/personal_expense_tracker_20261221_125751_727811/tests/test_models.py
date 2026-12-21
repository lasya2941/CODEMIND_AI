import pytest
from models import Transaction

def test_valid_transaction():
    t = Transaction(id=1, type="Expense", amount=50.0, category="Food", date="2023-10-01", description="Lunch")
    t.validate()  # Should not raise exception

def test_invalid_type():
    t = Transaction(id=1, type="Invalid", amount=50.0, category="Food", date="2023-10-01", description="")
    with pytest.raises(ValueError, match="Transaction type must be 'Income' or 'Expense'."):
        t.validate()

def test_invalid_amount():
    t = Transaction(id=1, type="Expense", amount=-10.0, category="Food", date="2023-10-01", description="")
    with pytest.raises(ValueError, match="Amount must be greater than zero."):
        t.validate()

def test_invalid_category():
    t = Transaction(id=1, type="Income", amount=100.0, category="   ", date="2023-10-01", description="")
    with pytest.raises(ValueError, match="Category cannot be empty."):
        t.validate()

def test_invalid_date():
    t = Transaction(id=1, type="Income", amount=100.0, category="Salary", date="2023/10/01", description="")
    with pytest.raises(ValueError, match="Date must be in YYYY-MM-DD format."):
        t.validate()
