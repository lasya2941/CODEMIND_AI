from typing import List, Optional
from employee import Employee
from database import Database

class EmployeeManager:
    def __init__(self, database: Database):
        self.db = database

    def add_employee(self, emp_id: str, name: str, department: str, salary: float) -> bool:
        if not emp_id or not name or not department:
            raise ValueError("Employee ID, name, and department cannot be empty.")
        if salary < 0:
            raise ValueError("Salary cannot be negative.")
        
        employees = self.db.load_all()
        if any(emp.emp_id == emp_id for emp in employees):
            raise ValueError(f"Employee with ID '{emp_id}' already exists.")

        new_emp = Employee(emp_id, name, department, salary)
        employees.append(new_emp)
        self.db.save_all(employees)
        return True

    def view_employees(self) -> List[Employee]:
        return self.db.load_all()

    def search_employee(self, keyword: str) -> List[Employee]:
        if not keyword:
            return []
        keyword_lower = keyword.lower()
        employees = self.db.load_all()
        return [
            emp for emp in employees
            if keyword_lower in emp.emp_id.lower()
            or keyword_lower in emp.name.lower()
            or keyword_lower in emp.department.lower()
        ]

    def update_salary(self, emp_id: str, new_salary: float) -> bool:
        if new_salary < 0:
            raise ValueError("Salary cannot be negative.")
        
        employees = self.db.load_all()
        for emp in employees:
            if emp.emp_id == emp_id:
                emp.salary = new_salary
                self.db.save_all(employees)
                return True
        raise ValueError(f"Employee with ID '{emp_id}' not found.")

    def delete_employee(self, emp_id: str) -> bool:
        employees = self.db.load_all()
        initial_count = len(employees)
        employees = [emp for emp in employees if emp.emp_id != emp_id]
        
        if len(employees) == initial_count:
            raise ValueError(f"Employee with ID '{emp_id}' not found.")
        
        self.db.save_all(employees)
        return True
