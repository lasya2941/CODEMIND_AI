import os
import pytest
from database import Database
from manager import EmployeeManager
from employee import Employee

@pytest.fixture
def temp_db(tmp_path):
    db_file = tmp_path / "test_employees.json"
    db = Database(str(db_file))
    return db

@pytest.fixture
def manager(temp_db):
    return EmployeeManager(temp_db)

def test_add_employee(manager):
    assert manager.add_employee("E001", "Alice Smith", "Engineering", 75000.0) is True
    employees = manager.view_employees()
    assert len(employees) == 1
    assert employees[0].emp_id == "E001"
    assert employees[0].name == "Alice Smith"
    assert employees[0].department == "Engineering"
    assert employees[0].salary == 75000.0

def test_add_duplicate_employee(manager):
    manager.add_employee("E001", "Alice Smith", "Engineering", 75000.0)
    with pytest.raises(ValueError, match="already exists"):
        manager.add_employee("E001", "Bob Jones", "Marketing", 60000.0)

def test_add_negative_salary(manager):
    with pytest.raises(ValueError, match="cannot be negative"):
        manager.add_employee("E002", "Charlie Brown", "HR", -1000.0)

def test_view_employees(manager):
    manager.add_employee("E001", "Alice Smith", "Engineering", 75000.0)
    manager.add_employee("E002", "Bob Jones", "Marketing", 65000.0)
    employees = manager.view_employees()
    assert len(employees) == 2

def test_search_employee(manager):
    manager.add_employee("E001", "Alice Smith", "Engineering", 75000.0)
    manager.add_employee("E002", "Bob Jones", "Marketing", 65000.0)
    
    results_by_name = manager.search_employee("alice")
    assert len(results_by_name) == 1
    assert results_by_name[0].name == "Alice Smith"

    results_by_dept = manager.search_employee("market")
    assert len(results_by_dept) == 1
    assert results_by_dept[0].emp_id == "E002"

    results_by_id = manager.search_employee("E001")
    assert len(results_by_id) == 1

    results_none = manager.search_employee("Nonexistent")
    assert len(results_none) == 0

def test_update_salary(manager):
    manager.add_employee("E001", "Alice Smith", "Engineering", 75000.0)
    assert manager.update_salary("E001", 85000.0) is True
    
    employees = manager.view_employees()
    assert employees[0].salary == 85000.0

def test_update_salary_not_found(manager):
    with pytest.raises(ValueError, match="not found"):
        manager.update_salary("E999", 50000.0)

def test_update_salary_negative(manager):
    manager.add_employee("E001", "Alice Smith", "Engineering", 75000.0)
    with pytest.raises(ValueError, match="cannot be negative"):
        manager.update_salary("E001", -500.0)

def test_delete_employee(manager):
    manager.add_employee("E001", "Alice Smith", "Engineering", 75000.0)
    assert manager.delete_employee("E001") is True
    assert len(manager.view_employees()) == 0

def test_delete_employee_not_found(manager):
    with pytest.raises(ValueError, match="not found"):
        manager.delete_employee("E999")
