import os
import pytest
from expense_tracker.tracker import ExpenseTracker
from expense_tracker.storage import Storage

@pytest.fixture
def temp_storage(tmp_path):
    file_path = tmp_path / "test_expenses.json"
    return Storage(filepath=str(file_path))

@pytest.fixture
def tracker(temp_storage):
    return ExpenseTracker(storage=temp_storage)

def test_add_expense(tracker):
    exp = tracker.add_expense(50.0, "Food", "2023-10-01", "Lunch")
    assert exp.id == 1
    assert exp.amount == 50.0
    assert exp.category == "Food"
    assert exp.date == "2023-10-01"
    assert exp.description == "Lunch"
    assert len(tracker.get_all_expenses()) == 1

def test_add_expense_validation(tracker):
    with pytest.raises(ValueError):
        tracker.add_expense(-10.0, "Food", "2023-10-01", "Invalid")
    with pytest.raises(ValueError):
        tracker.add_expense(10.0, "Food", "23-10-2023", "Invalid date")
    with pytest.raises(ValueError):
        tracker.add_expense(10.0, "   ", "2023-10-01", "Empty category")

def test_search_by_category(tracker):
    tracker.add_expense(20.0, "Transport", "2023-10-02", "Bus")
    tracker.add_expense(15.0, "Food", "2023-10-03", "Snack")
    food_expenses = tracker.search_by_category("food")
    assert len(food_expenses) == 1
    assert food_expenses[0].description == "Snack"

def test_calculate_total(tracker):
    tracker.add_expense(10.0, "A", "2023-10-01", "Test 1")
    tracker.add_expense(25.5, "B", "2023-10-02", "Test 2")
    assert tracker.calculate_total() == 35.5

def test_calculate_monthly(tracker):
    tracker.add_expense(100.0, "Rent", "2023-10-01", "October Rent")
    tracker.add_expense(50.0, "Food", "2023-11-01", "November Food")
    assert tracker.calculate_monthly("2023-10") == 100.0
    assert tracker.calculate_monthly("2023-11") == 50.0
    assert tracker.calculate_monthly("2023-12") == 0.0
    
    with pytest.raises(ValueError):
        tracker.calculate_monthly("10-2023")

def test_get_highest_expense(tracker):
    assert tracker.get_highest_expense() is None
    tracker.add_expense(10.0, "A", "2023-10-01", "Low")
    tracker.add_expense(150.0, "B", "2023-10-02", "High")
    tracker.add_expense(50.0, "C", "2023-10-03", "Medium")
    highest = tracker.get_highest_expense()
    assert highest.amount == 150.0
    assert highest.description == "High"

def test_delete_expense(tracker):
    exp = tracker.add_expense(30.0, "Misc", "2023-10-01", "To delete")
    assert len(tracker.get_all_expenses()) == 1
    deleted = tracker.delete_expense(exp.id)
    assert deleted is True
    assert len(tracker.get_all_expenses()) == 0
    assert tracker.delete_expense(999) is False
