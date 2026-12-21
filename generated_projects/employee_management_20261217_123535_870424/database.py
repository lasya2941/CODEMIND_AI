import json
import os
from typing import List
from employee import Employee

class Database:
    def __init__(self, filename: str = "employees.json"):
        self.filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        if not os.path.exists(self.filename):
            self.save_all([])

    def load_all(self) -> List[Employee]:
        try:
            if not os.path.exists(self.filename):
                return []
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [Employee.from_dict(item) for item in data]
        except (json.JSONDecodeError, IOError):
            return []

    def save_all(self, employees: List[Employee]) -> None:
        try:
            data = [emp.to_dict() for emp in employees]
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            raise RuntimeError(f"Failed to save data to database: {e}")
