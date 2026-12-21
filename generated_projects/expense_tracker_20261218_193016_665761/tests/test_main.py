import os
import pytest
from expense_tracker.models import Expense
from expense_tracker.storage import Storage
from expense_tracker.tracker import ExpenseTracker

@pytest.fixture
def py_temp_storage(tmp_path):
    d = tmp_path / "sub"
    d.mkdir()
    f = d / "test_expenses.json"
    return str(f)

def test_expense_model():
    e = Expense(1, 50.0, "Food", "2023-10-01", "Lunch")
    assert e.id == 1
    assert e.amount == 50.0
    assert e.category == "Food"
    assert e.date == "2023-10-01"
    assert e.description == "Lunch"

    d = e.to_dict()
    e2 = Expense.from_dict(d)
    assert e2.id == e.id
    assert e2.amount == e.amount
    assert e2.category == e.category
    assert e2.date == e.date
    assert e2.description == e.description

def test_storage_load_save(py_temp_storage):
    storage = Storage(py_temp_storage)
    assert storage.load_expenses() == []

    expenses = [Expense(1, 100.0, "Rent", "2023-10-01", "Monthly Rent")]
    storage.save_expenses(expenses)

    loaded = storage.load_expenses()
    assert len(loaded) == 1
    assert loaded[0].amount == 100.0
    assert loaded[0].category == "Rent"

def test_tracker_add_expense(py_temp_storage):
    storage = Storage(py_temp_storage)
    tracker = ExpenseTracker(storage)

    exp = tracker.add_expense(25.5, "Transport", "2023-10-05", "Bus ticket")
    assert exp.id == 1
    assert len(tracker.get_all_expenses()) == 1

    # Test invalid amount
    with pytest.raises(ValueError):
        tracker.add_expense(0, "Food", "2023-10-05", "Invalid")

    with pytest.raises(ValueError):
        tracker.add_expense(-10, "Food", "2023-10-05", "Invalid")

    # Test empty category/date
    with pytest.raises(ValueError):
        tracker.add_expense(10, "", "2023-10-05", "Invalid")

    with pytest.raises(ValueError):
        tracker.add_expense(10, "Food", "", "Invalid")

    # Test invalid date format
    with pytest.raises(ValueError):
        tracker.add_expense(10, "Food", "10-05-2023", "Invalid")

def test_tracker_search_by_category(py_temp_storage):
    storage = Storage(py_temp_storage)
    tracker = ExpenseTracker(storage)

    tracker.add_expense(10.0, "Food", "2023-10-01", "Snack")
    tracker.add_expense(20.0, "Food", "2023-10-02", "Dinner")
    tracker.add_expense(100.0, "Tech", "2023-10-03", "Mouse")

    food_expenses = tracker.search_by_category("food")
    assert len(food_expenses) == 2
    assert all(e.category.lower() == "food" for e in food_expenses)

    other_expenses = tracker.search_by_category("Entertainment")
    assert len(other_expenses) == 0

def test_tracker_calculations(py_temp_storage):
    storage = Storage(py_temp_storage)
    tracker = ExpenseTracker(storage)

    tracker.add_expense(50.0, "Food", "2023-10-10", "Groceries")
    tracker.add_expense(150.0, "Rent", "2023-10-15", "Apartment")
    tracker.add_expense(30.0, "Food", "2023-11-01", "Groceries Nov")

    assert tracker.calculate_total() == 230.0
    assert tracker.calculate_monthly("2023-10") == 200.0
    assert tracker.calculate_monthly("2023-11") == 30.0
    assert tracker.calculate_monthly("2023-12") == 0.0

def test_tracker_highest_expense(py_temp_storage):
    storage = Storage(py_temp_storage)
    tracker = ExpenseTracker(storage)

    assert tracker.get_highest_expense() is None

    tracker.add_expense(40.0, "Food", "2023-10-01", "A")
    tracker.add_expense(250.0, "Tech", "2023-10-02", "B")
    tracker.add_expense(100.0, "Travel", "2023-10-03", "C")

    highest = tracker.get_highest_expense()
    assert highest is not None
    assert highest.amount == 250.0
    assert highest.category == "Tech"

def test_tracker_delete_expense(py_temp_storage):
    storage = Storage(py_temp_storage)
    tracker = ExpenseTracker(storage)

    exp1 = tracker.add_expense(15.0, "Food", "2023-10-01", "Coffee")
    exp2 = tracker.add_expense(45.0, "Book", "2023-10-02", "Novel")

    assert len(tracker.get_all_expenses()) == 2

    success = tracker.delete_expense(exp1.id)
    assert success is True
    assert len(tracker.get_all_expenses()) == 1
    assert tracker.get_all_expenses()[0].id == exp2.id

    # Delete non-existent
    success_false = tracker.delete_expense(999)
    assert success_false is False
