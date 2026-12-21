import json
import os
from typing import List, Dict, Any
from models import Student, AttendanceRecord


class StorageManager:
    def __init__(self, data_file: str = "attendance_data.json"):
        self.data_file = data_file
        self._initialize_storage()

    def _initialize_storage(self) -> None:
        if not os.path.exists(self.data_file):
            self.save_data([], [])

    def load_data(self) -> tuple[List[Student], List[AttendanceRecord]]:
        if not os.path.exists(self.data_file):
            return [], []
        try:
            with open(self.data_file, "r", encoding="utf-8") as f:
                raw = json.load(f)
                students_data = raw.get("students", [])
                attendance_data = raw.get("attendance", [])
                
                students = [Student.from_dict(s) for s in students_data]
                attendance = [AttendanceRecord.from_dict(a) for a in attendance_data]
                return students, attendance
        except (json.JSONDecodeError, IOError):
            return [], []

    def save_data(self, students: List[Student], attendance: List[AttendanceRecord]) -> None:
        payload = {
            "students": [s.to_dict() for s in students],
            "attendance": [a.to_dict() for a in attendance]
        }
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=4)
